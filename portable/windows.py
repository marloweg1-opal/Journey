"""Local Windows owner, folder identity and private-state primitives."""
from contextlib import contextmanager
import ctypes as c
from ctypes import wintypes as w
import os
from pathlib import Path

BLOCKED_ATTRIBUTES = 0x0002 | 0x0004 | 0x0400 | 0x1000 | 0x40000 | 0x400000

class RuntimeDenied(PermissionError):
    pass

def api():
    if os.name != 'nt':
        raise OSError('Windows required')
    k = c.WinDLL('kernel32', use_last_error=True)
    declarations = {
        'CreateFileW': ([w.LPCWSTR, w.DWORD, w.DWORD, c.c_void_p, w.DWORD, w.DWORD, w.HANDLE], w.HANDLE),
        'GetCurrentProcess': ([], w.HANDLE),
        'LocalFree': ([c.c_void_p], c.c_void_p),
        'GetDriveTypeW': ([w.LPCWSTR], w.UINT),
        'GetVolumeInformationW': ([w.LPCWSTR, w.LPWSTR, w.DWORD, c.c_void_p, c.c_void_p, c.c_void_p, w.LPWSTR, w.DWORD], w.BOOL),
        'CreateMutexW': ([c.c_void_p, w.BOOL, w.LPCWSTR], w.HANDLE),
        'CloseHandle': ([w.HANDLE], w.BOOL),
        'GetFileInformationByHandleEx': ([w.HANDLE, c.c_int, c.c_void_p, w.DWORD], w.BOOL),
    }
    for name, (args, result) in declarations.items():
        fn = getattr(k, name)
        fn.argtypes, fn.restype = args, result
    return k


def checked(ok):
    if not ok:
        raise c.WinError(c.get_last_error())


def sid_text(sid):
    adv=c.WinDLL('advapi32',use_last_error=True)
    fn=adv.ConvertSidToStringSidW
    fn.argtypes,fn.restype=[c.c_void_p,c.POINTER(c.c_void_p)],w.BOOL
    text=c.c_void_p();checked(fn(sid,c.byref(text)))
    try:return c.wstring_at(text)
    finally:api().LocalFree(text)

def account_sid():
    adv,k=c.WinDLL('advapi32',use_last_error=True),api()
    adv.OpenProcessToken.argtypes=[w.HANDLE,w.DWORD,c.POINTER(w.HANDLE)]
    adv.OpenProcessToken.restype=w.BOOL
    token=w.HANDLE();checked(adv.OpenProcessToken(k.GetCurrentProcess(),8,c.byref(token)))
    try:
        fn=adv.GetTokenInformation
        fn.argtypes,fn.restype=[w.HANDLE,c.c_int,c.c_void_p,w.DWORD,c.POINTER(w.DWORD)],w.BOOL
        size=w.DWORD();fn(token,1,None,0,c.byref(size))
        if not 0<size.value<=4096:raise RuntimeDenied('Account token unavailable')
        data=c.create_string_buffer(size.value)
        checked(fn(token,1,data,len(data),c.byref(size)))
        return sid_text(c.c_void_p.from_buffer(data).value)
    finally:k.CloseHandle(token)

@contextmanager
def pinned(path, *, guard, private=False):
    """Pin and check directory components without following reparse points."""
    path=Path(path)
    if not path.is_absolute() or '..' in path.parts or ':' in str(path)[2:] or str(path).startswith('\\\\'):
        raise RuntimeDenied('Unambiguous local path required')
    k=api();handles=[]
    class Tag(c.Structure):_fields_=[('attributes',w.DWORD),('tag',w.DWORD)]
    try:
        for part in [*reversed(path.parents),path]:
            guard(part)
            h=k.CreateFileW(str(part),0x80,3,None,3,0x02200000,None)
            if h==c.c_void_p(-1).value:raise c.WinError(c.get_last_error())
            handles.append(h);tag=Tag()
            checked(k.GetFileInformationByHandleEx(h,9,c.byref(tag),c.sizeof(tag)))
            if tag.attributes&0x400:raise RuntimeDenied('Reparse path held')
            if not private and part != Path(path.anchor) and tag.attributes & BLOCKED_ATTRIBUTES:
                raise RuntimeDenied('Protected or offline directory')
            if not tag.attributes&0x10:raise RuntimeDenied('Non-directory ancestor')
        yield handles[-1]
    finally:
        for h in reversed(handles):k.CloseHandle(h)

def secure_owner(path,sid, *, private=False):
    """Inspect owner/DACL, never change it. Same-account interference is possible."""
    adv=c.WinDLL('advapi32',use_last_error=True)
    adv.GetFileSecurityW.argtypes=[w.LPCWSTR,w.DWORD,c.c_void_p,w.DWORD,c.POINTER(w.DWORD)]
    adv.GetFileSecurityW.restype=w.BOOL
    size=w.DWORD();adv.GetFileSecurityW(str(path),5 if private else 1,None,0,c.byref(size))
    if not 0<size.value<=65536:raise RuntimeDenied('Runtime security descriptor unavailable')
    data=c.create_string_buffer(size.value)
    checked(adv.GetFileSecurityW(str(path),5 if private else 1,data,len(data),c.byref(size)))
    owner,defaulted=c.c_void_p(),w.BOOL()
    adv.GetSecurityDescriptorOwner.argtypes=[c.c_void_p,c.POINTER(c.c_void_p),c.POINTER(w.BOOL)]
    adv.GetSecurityDescriptorOwner.restype=w.BOOL
    checked(adv.GetSecurityDescriptorOwner(data,c.byref(owner),c.byref(defaulted)))
    if sid_text(owner)!=sid:raise RuntimeDenied('Runtime record not owned by this account')
    if not private:
        return
    present,acl=w.BOOL(),c.c_void_p()
    adv.GetSecurityDescriptorDacl.argtypes=[c.c_void_p,c.POINTER(w.BOOL),c.POINTER(c.c_void_p),c.POINTER(w.BOOL)]
    adv.GetSecurityDescriptorDacl.restype=w.BOOL
    checked(adv.GetSecurityDescriptorDacl(data,c.byref(present),c.byref(acl),c.byref(defaulted)))
    if not present.value or not acl.value:raise RuntimeDenied('Unrestricted runtime DACL refused')
    class Info(c.Structure):_fields_=[('count',w.DWORD),('used',w.DWORD),('free',w.DWORD)]
    info=Info()
    adv.GetAclInformation.argtypes=[c.c_void_p,c.c_void_p,w.DWORD,c.c_int];adv.GetAclInformation.restype=w.BOOL
    checked(adv.GetAclInformation(acl,c.byref(info),c.sizeof(info),2))
    adv.GetAce.argtypes=[c.c_void_p,w.DWORD,c.POINTER(c.c_void_p)];adv.GetAce.restype=w.BOOL
    for i in range(info.count):
        ace=c.c_void_p();checked(adv.GetAce(acl,i,c.byref(ace)))
        kind=c.c_ubyte.from_address(ace.value).value;flags=c.c_ubyte.from_address(ace.value+1).value
        if flags&8 or kind==1:continue
        if kind!=0:raise RuntimeDenied('Unsupported runtime access-control entry')
        mask=w.DWORD.from_address(ace.value+4).value;trustee=sid_text(ace.value+8)
        writes=0x40000000|0x10000000|0x10000|0x40000|0x80000|2|4|0x10|0x100|0x40
        if mask&writes and trustee not in {sid,'S-1-5-18','S-1-5-32-544'}:
            raise RuntimeDenied('Another account/group can modify runtime records')

def create_private_directory(path,sid):
    """Restrict ONLY a new control directory at creation; never edit an ACL."""
    if sid!=account_sid():raise RuntimeDenied('Private directory owner mismatch')
    adv=c.WinDLL('advapi32',use_last_error=True)
    fn=adv.ConvertStringSecurityDescriptorToSecurityDescriptorW
    fn.argtypes,fn.restype=[w.LPCWSTR,w.DWORD,c.POINTER(c.c_void_p),c.POINTER(w.DWORD)],w.BOOL
    descriptor=c.c_void_p();size=w.DWORD()
    sddl='O:'+sid+'D:P(A;OICI;FA;;;'+sid+')(A;OICI;FA;;;SY)(A;OICI;FA;;;BA)'
    checked(fn(sddl,1,c.byref(descriptor),c.byref(size)))
    class Attributes(c.Structure):
        _fields_=[('length',w.DWORD),('descriptor',c.c_void_p),('inherit',w.BOOL)]
    security=Attributes(c.sizeof(Attributes),descriptor,False)
    k=api();k.CreateDirectoryW.argtypes=[w.LPCWSTR,c.POINTER(Attributes)];k.CreateDirectoryW.restype=w.BOOL
    try:
        if not k.CreateDirectoryW(str(path),c.byref(security)):
            error=c.get_last_error()
            if error==183:raise FileExistsError('Control directory appeared; revalidate it')
            raise c.WinError(error)
    finally:k.LocalFree(descriptor)




def directory_identity(handle, path):
    class FileId(c.Structure):
        _fields_ = [('volume', c.c_ulonglong), ('id', c.c_ubyte * 16)]

    k = api()
    final = k.GetFinalPathNameByHandleW
    final.argtypes = [w.HANDLE, w.LPWSTR, w.DWORD, w.DWORD]
    final.restype = w.DWORD
    name = c.create_unicode_buffer(32768)
    length = final(handle, name, len(name), 0)
    if (not 0 < length < len(name) or not name.value.startswith('\\\\?\\')
            or os.path.normcase(name.value[4:]) != os.path.normcase(str(path))):
        raise RuntimeDenied('The folder resolves through a different path')
    file_id = FileId()
    checked(k.GetFileInformationByHandleEx(handle, 18, c.byref(file_id), c.sizeof(file_id)))
    return f'{file_id.volume}:{bytes(file_id.id).hex()}'


def require_fixed_ntfs(path):
    k = api()
    fs = c.create_unicode_buffer(32)
    if k.GetDriveTypeW(path.anchor) != 3:
        raise RuntimeDenied('A fixed local drive is required')
    checked(k.GetVolumeInformationW(path.anchor, None, 0, None, None, None, fs, len(fs)))
    if fs.value != 'NTFS':
        raise RuntimeDenied('This candidate supports fixed NTFS folders')


@contextmanager
def state_owner(key):
    k = api()
    c.set_last_error(0)
    handle = k.CreateMutexW(None, False, 'Global\\Journey.Portable.' + key)
    if not handle:
        raise c.WinError(c.get_last_error())
    existing = c.get_last_error() == 183
    try:
        if existing:
            raise RuntimeDenied('Another session owns these Journey records')
        yield
    finally:
        k.CloseHandle(handle)


def confirm(message):
    # Adapted from the installed stewardship confirmation. Positive default is No.
    user = c.WinDLL('user32', use_last_error=True)
    box = user.MessageBoxW
    box.argtypes = [w.HWND, w.LPCWSTR, w.LPCWSTR, w.UINT]
    box.restype = c.c_int
    return box(None, message, 'Journey · One metadata review', 0x50124) == 6
