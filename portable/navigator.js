"use strict";
const byId = (id) => document.getElementById(id);
const token = new URLSearchParams(location.hash.replace(/^#/, "session=")).get("session");
const onReceipt = (id) => recent.find((item) => item.id === id);
let selected;
let recent = [];
let opening = false;

function text(parent, tag, value) {
  const element = document.createElement(tag);
  element.textContent = value;
  parent.append(element);
  return element;
}

function announce(value) {
  byId("status").textContent = value;
}

async function request(path, payload) {
  const headers = {"X-Journey-Session": token || ""};
  const options = {headers, cache: "no-store"};
  if (payload) {
    options.method = "POST";
    headers["Content-Type"] = "application/json";
    options.body = JSON.stringify(payload);
  }
  const response = await fetch("/api/" + path, options);
  const data = await response.json();
  if (!response.ok) throw new Error(data.error);
  return data;
}

const labels = {
  PREVIEWED: "Ready for your decision",
  CONFIRMING: "Waiting for the Windows confirmation",
  RUNNING: "Checking metadata",
  COMPLETE: "Metadata check completed",
  DECLINED: "Declined",
  REVOKED: "Permission withdrawn",
  INTERRUPTED: "Interrupted. Prepare a fresh review to continue.",
  BLOCKED: "Stopped. Journey could not verify the folder, its policy, or its access.",
  WITHHELD: "Review withheld by current folder policy.",
  EXPIRED: "Expired. Prepare a fresh review to continue."
};

function show(record, focus = true) {
  selected = record;
  byId("decision").hidden = false;
  const panel = byId("review");
  panel.replaceChildren();
  text(panel, "p", labels[record.state]);
  text(panel, "p", record.path);
  text(panel, "p", record.purpose);
  if (record.state === "PREVIEWED") {
    text(panel, "p", "Windows asks whether to approve and start this check. Choose No to decline.");
    text(panel, "p", "This grants one metadata check. Journey will leave your files as they are.");
    text(panel, "p", "Expires at " + new Date(record.deadline * 1000).toLocaleTimeString());
  }
  if (record.outcome) {
    const {entries, checked, skipped, partial} = record.outcome;
    text(panel, "p", (partial ? "Partial coverage. " : "") +
      checked + " checked, " + entries.length + " visible, " + skipped + " skipped." +
      (record.outcome.withheld ? " Some previously recorded entries are withheld by current policy." : ""));
    const list = text(panel, "ul", "");
    for (const item of entries) {
      text(list, "li", item.name + " · " + item.kind + " · " +
        (item.size === null ? "" : item.size + " bytes · ") +
        new Date(item.modified).toLocaleString());
    }
  }
  const technical = text(panel, "details", "");
  text(technical, "summary", "Receipt details");
  text(technical, "p", "Review " + record.id);
  text(technical, "p", "Scope fingerprint " + record.digest);
  const active = ["PREVIEWED", "CONFIRMING", "RUNNING"].includes(record.state);
  byId("controls").hidden = !active;
  byId("correct").hidden = record.state !== "PREVIEWED";
  byId("approve").disabled = opening || record.state !== "PREVIEWED";
  if (focus) byId("decision-title").focus();
}

async function refresh() {
  const session = await request("session");
  recent = session.reviews;
  const history = byId("history");
  history.replaceChildren();
  if (!recent.length) text(history, "li", "No reviews yet.");
  for (const item of recent) {
    const button = text(text(history, "li", ""), "button", [labels[item.state], item.path, item.purpose].filter(Boolean).join(" · "));
    button.type = "button";
    button.addEventListener("click", () => show(onReceipt(item.id)));
  }
  return session;
}

byId("review-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  byId("preview").disabled = true;
  try {
    show(await request("preview", {path: byId("folder").value, purpose: byId("purpose").value}));
    announce("Your review is ready.");
    await refresh();
  } catch (error) { announce(error.message); }
  finally { byId("preview").disabled = false; }
});

byId("approve").addEventListener("click", async () => {
  const {id, digest} = selected;
  opening = true;
  byId("approve").disabled = true;
  announce("Waiting for the Windows confirmation. You can withdraw this review here.");
  try {
    const result = await request("decide", {id, digest});
    if (selected.id === id) show(result);
    announce(labels[result.state]);
    await refresh();
  } catch (error) { announce(error.message); }
  finally {
    opening = false;
    if (selected.id === id && selected.state === "PREVIEWED") byId("approve").disabled = false;
  }
});

byId("withdraw").addEventListener("click", async () => {
  try {
    const result = await request("withdraw", {id: selected.id});
    show(result);
    announce(labels[result.state]);
    await refresh();
  } catch (error) { announce(error.message); }
});

byId("correct").addEventListener("click", async () => {
  try {
    const prior = await request("withdraw", {id: selected.id});
    show(prior, false);
    byId("folder").focus();
    announce("The prior review was withdrawn. Update the folder or purpose and prepare a fresh review.");
    await refresh();
  } catch (error) { announce(error.message); }
});

refresh().then((session) => {
  const capability = session.file_changes === "unavailable" ? " File changes are unavailable." : "";
  announce("Ready. No folders have standing access." + capability);
  byId("preview").disabled = false;
}).catch((error) => announce(error.message));
