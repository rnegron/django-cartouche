(function () {
  "use strict";

  const dataEl = document.getElementById("cartouche-data");
  if (!dataEl) return;
  const data = JSON.parse(dataEl.textContent);
  const entries = new Map();
  for (const entry of data.t) {
    entry.editors = [];
    entry.saving = false;
    entries.set(entry.msgstr, entries.has(entry.msgstr) ? null : entry);
  }

  const status = document.createElement("div");
  status.className = "cartouche-status";
  status.lang = "en";
  status.setAttribute("role", "status");
  let timeout;
  function announce(message, duration) {
    clearTimeout(timeout);
    status.textContent = message;
    if (duration) timeout = setTimeout(() => status.replaceChildren(), duration);
  }

  const menu = document.createElement("div");
  menu.className = "cartouche-menu";
  menu.popover = "auto";
  menu.lang = "en";
  menu.innerHTML = `
    <button type="button" data-action="edit">Edit text</button>
    <button type="button" data-action="open"></button>
  `;
  const [edit, action] = menu.children;
  const dismiss = () => menu.hidePopover();
  window.addEventListener("scroll", dismiss, true);
  window.addEventListener("resize", dismiss);
  menu.onkeydown = (event) => {
    if (event.key !== "Tab") return;
    const next = event.shiftKey ? edit : action;
    if (event.target === next) return menu.hidePopover();
    event.preventDefault();
    next.focus();
  };

  function originalAction(trigger, entry) {
    const field = trigger.control;
    if (field?.type === "checkbox") {
      return [field.checked ? "Uncheck" : "Check", () => field.click()];
    }
    if (field?.type === "radio") return ["Select", () => field.click()];
    if (field) return ["Focus field", () => field.focus()];
    const click = () => trigger.click();
    if (trigger.tagName === "A") return ["Open link", click];
    if (trigger.tagName === "SUMMARY") {
      return [trigger.parentElement.open ? "Hide details" : "Show details", click];
    }
    return [entry.msgid, click];
  }

  function showMenu(span, trigger, entry) {
    const [caption, perform] = originalAction(trigger, entry);
    action.textContent = caption;
    menu.showPopover();
    const rect = trigger.getBoundingClientRect();
    const label = span.getBoundingClientRect();
    const width = menu.offsetWidth;
    const height = menu.offsetHeight;
    const above = rect.top - height - 8;
    let left = rect.left;
    let top = rect.bottom + 8;
    if (trigger.control && label.right + width + 20 <= innerWidth) {
      left = label.right + 12;
      const field = trigger.control.getBoundingClientRect();
      top = label.top + (label.height - height) / 2;
      if (field.top >= label.bottom) top = Math.min(top, field.top - height - 3);
    } else if (above >= 8 && (trigger.control || top + height + 8 > innerHeight)) {
      top = above;
    }
    menu.style.top = `${Math.max(8, Math.min(top, innerHeight - height - 8))}px`;
    menu.style.left = `${Math.max(8, Math.min(left, innerWidth - width - 8))}px`;
    edit.onclick = () => {
      menu.hidePopover();
      span.contentEditable = "plaintext-only";
      span.focus();
    };
    action.onclick = () => {
      menu.hidePopover();
      perform();
    };
    edit.focus({ preventScroll: true });
  }

  function walk(node) {
    if (node.nodeType === Node.TEXT_NODE) {
      const text = node.data;
      const key = entries.has(text) ? text : text.trim();
      const entry = entries.get(key);
      if (!key || !entry) return;
      const start = text.indexOf(key);
      let trigger = node.parentElement.closest("a[href], button, label, summary, [onclick]");
      if (trigger?.tagName === "LABEL" && !trigger.control) trigger = null;
      if (trigger?.control?.matches(":disabled")) return;
      const span = editor(entry, trigger);
      node.replaceWith(text.slice(0, start), span, text.slice(start + key.length));
    } else if (
      node.nodeType === Node.ELEMENT_NODE &&
      !node.matches(
        'script, style, textarea, input, noscript, iframe, select, :disabled, [inert], [contenteditable], [translate="no" i]'
      )
    ) {
      for (const child of [...node.childNodes]) walk(child);
    }
  }

  function editor(entry, trigger) {
    const span = document.createElement("span");
    span.className = "cartouche";
    function render() {
      span.contentEditable = trigger || entry.saving ? "false" : "plaintext-only";
      span.classList.toggle("cartouche--saving", entry.saving);
      span.classList.toggle("cartouche--untranslated", entry.msgstr === entry.msgid);
      if (!entry.saving) span.textContent = entry.msgstr;
    }
    entry.editors.push(render);
    render();

    if (trigger) {
      trigger.addEventListener("keydown", (event) => {
        if (event.key !== "F2" || event.target !== trigger) return;
        if (event.defaultPrevented || entry.saving) return;
        event.preventDefault();
        showMenu(span, trigger, entry);
      });
      span.onclick = (event) => {
        event.preventDefault();
        event.stopPropagation();
        if (!span.isContentEditable && !entry.saving) showMenu(span, trigger, entry);
      };
    }

    span.onkeydown = (event) => {
      event.stopPropagation();
      if (event.isComposing) return;
      if (event.key === "Escape") span.textContent = entry.msgstr;
      else if (event.key !== "Enter" || event.shiftKey) return;
      event.preventDefault();
      span.blur();
      trigger?.focus({ preventScroll: true });
    };
    span.onblur = () => {
      if (trigger) span.contentEditable = "false";
      if (span.textContent !== entry.msgstr) save(entry, span);
    };
    return span;
  }

  async function save(entry, span) {
    const { msgid, ctx, editors } = entry;
    const msgstr = span.textContent;
    const locale = document.documentElement.lang;
    entry.saving = true;
    announce("Saving…");
    for (const render of editors) render();
    try {
      if (!locale) throw new Error("Set the page language in <html lang>.");
      const response = await fetch(data.saveUrl, {
        method: "POST",
        headers: { "Content-Type": "application/json", "X-CSRFToken": data.csrf },
        body: JSON.stringify({ msgid, msgstr, locale, ctx }),
      });
      if (response.status === 404) throw new Error(`Check django.po for this entry (${locale}).`);
      if (response.status === 403) throw new Error("Reload the page and try again.");
      if (!response.ok || !(await response.json()).ok) {
        throw new Error("Check the Django server log.");
      }
      entry.msgstr = msgstr || msgid;
      announce(msgstr ? "Translation saved" : "Source text restored", 1800);
    } catch (error) {
      announce(`Not saved. ${error.message}`, 6500);
    } finally {
      entry.saving = false;
      for (const render of editors) render();
    }
  }

  walk(document.body);
  document.body.append(menu, status);
})();
