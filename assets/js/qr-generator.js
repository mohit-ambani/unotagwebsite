/* Unotag free QR code generator — client-side only.
   Depends on assets/js/qrcode.min.js (qrcode-generator 2.0.4, MIT, vendored). */
(function () {
  "use strict";

  if (typeof qrcode !== "function") return;
  // Encode payloads as UTF-8 bytes so non-ASCII text (names, Hindi, symbols)
  // survives the round trip. Without this the library falls back to latin-1.
  qrcode.stringToBytes = qrcode.stringToBytesFuncs["UTF-8"];

  var $ = function (id) { return document.getElementById(id); };

  /* ---------------------------------------------------------------- state */
  var state = {
    type: "url",
    size: 512,
    margin: 4,
    ecl: "M",
    fg: "#0E1B33",
    bg: "#FFFFFF"
  };
  var current = null; // { text, qr, count }

  /* ------------------------------------------------------------- escaping */

  // WIFI: and MECARD-family payloads treat \ ; , : " as reserved.
  function escWifi(s) {
    return String(s == null ? "" : s).replace(/([\\;,:"])/g, "\\$1");
  }

  // vCard 3.0 text values: backslash, comma, semicolon and newlines escape.
  function escVcard(s) {
    return String(s == null ? "" : s)
      .replace(/\\/g, "\\\\")
      .replace(/\n/g, "\\n")
      .replace(/\r/g, "")
      .replace(/,/g, "\\,")
      .replace(/;/g, "\\;");
  }

  function digitsOnly(s) { return String(s || "").replace(/[^\d]/g, ""); }

  function phoneValue(s) {
    var raw = String(s || "").trim();
    var plus = raw.charAt(0) === "+";
    var d = digitsOnly(raw);
    return d ? (plus ? "+" + d : d) : "";
  }

  /* ------------------------------------------------------------- payloads */

  // Each builder returns { text: "<payload>", error: "<message>" }.
  var builders = {
    url: function (v) {
      var raw = (v.url || "").trim();
      if (!raw) return { text: "" };
      var out = raw;
      if (!/^[a-z][a-z0-9+.-]*:/i.test(out)) out = "https://" + out;
      if (!/^https?:\/\/[^\s/$.?#][^\s]*$/i.test(out)) {
        return { text: "", error: "That does not look like a valid web address." };
      }
      return { text: out };
    },

    text: function (v) {
      return { text: (v.text || "") };
    },

    whatsapp: function (v) {
      var d = digitsOnly(v.waNumber);
      if (!d) return { text: "" };
      if (d.length < 8 || d.length > 15) {
        return { text: "", error: "Enter the full number with country code, e.g. 919876543210." };
      }
      var msg = (v.waMessage || "").trim();
      return { text: "https://wa.me/" + d + (msg ? "?text=" + encodeURIComponent(msg) : "") };
    },

    email: function (v) {
      var to = (v.emailTo || "").trim();
      if (!to) return { text: "" };
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(to)) {
        return { text: "", error: "Enter a valid email address." };
      }
      var q = [];
      if ((v.emailSubject || "").trim()) q.push("subject=" + encodeURIComponent(v.emailSubject.trim()));
      if ((v.emailBody || "").trim()) q.push("body=" + encodeURIComponent(v.emailBody.trim()));
      return { text: "mailto:" + to + (q.length ? "?" + q.join("&") : "") };
    },

    phone: function (v) {
      var p = phoneValue(v.phoneNumber);
      if (!p) return { text: "" };
      if (digitsOnly(p).length < 6) return { text: "", error: "Enter a complete phone number." };
      return { text: "tel:" + p };
    },

    sms: function (v) {
      var p = phoneValue(v.smsNumber);
      if (!p) return { text: "" };
      if (digitsOnly(p).length < 6) return { text: "", error: "Enter a complete phone number." };
      var body = (v.smsMessage || "").trim();
      return { text: "SMSTO:" + p + ":" + body };
    },

    vcard: function (v) {
      var first = (v.vcFirst || "").trim();
      var last = (v.vcLast || "").trim();
      var org = (v.vcOrg || "").trim();
      if (!first && !last && !org) return { text: "" };

      var full = (first + " " + last).trim() || org;
      var lines = [
        "BEGIN:VCARD",
        "VERSION:3.0",
        "N:" + escVcard(last) + ";" + escVcard(first) + ";;;",
        "FN:" + escVcard(full)
      ];
      if (org) lines.push("ORG:" + escVcard(org));
      if ((v.vcTitle || "").trim()) lines.push("TITLE:" + escVcard(v.vcTitle.trim()));
      if (phoneValue(v.vcPhone)) lines.push("TEL;TYPE=CELL:" + phoneValue(v.vcPhone));
      if ((v.vcEmail || "").trim()) {
        if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.vcEmail.trim())) {
          return { text: "", error: "Enter a valid email address for the contact." };
        }
        lines.push("EMAIL;TYPE=INTERNET:" + escVcard(v.vcEmail.trim()));
      }
      if ((v.vcUrl || "").trim()) {
        var u = v.vcUrl.trim();
        if (!/^[a-z][a-z0-9+.-]*:/i.test(u)) u = "https://" + u;
        lines.push("URL:" + escVcard(u));
      }
      if ((v.vcAddress || "").trim()) {
        // ADR is structured: pobox;ext;street;city;region;postcode;country
        lines.push("ADR;TYPE=WORK:;;" + escVcard(v.vcAddress.trim()) + ";;;;");
      }
      lines.push("END:VCARD");
      return { text: lines.join("\n") };
    },

    wifi: function (v) {
      var ssid = v.wifiSsid || "";
      if (!ssid.trim()) return { text: "" };
      var enc = v.wifiEnc || "WPA";
      var pass = v.wifiPass || "";
      if (enc !== "nopass" && !pass) {
        return { text: "", error: "Enter the network password, or set security to None." };
      }
      var out = "WIFI:T:" + enc + ";S:" + escWifi(ssid) + ";";
      if (enc !== "nopass") out += "P:" + escWifi(pass) + ";";
      if (v.wifiHidden) out += "H:true;";
      return { text: out + ";" };
    },

    upi: function (v) {
      var pa = (v.upiId || "").trim();
      if (!pa) return { text: "" };
      if (!/^[a-zA-Z0-9._-]{2,}@[a-zA-Z][a-zA-Z0-9.]{1,}$/.test(pa)) {
        return { text: "", error: "Enter a valid UPI ID, e.g. name@bank." };
      }
      var parts = ["pa=" + encodeURIComponent(pa)];
      var pn = (v.upiName || "").trim();
      if (pn) parts.push("pn=" + encodeURIComponent(pn));
      var am = (v.upiAmount || "").trim();
      if (am) {
        if (!/^\d+(\.\d{1,2})?$/.test(am) || Number(am) <= 0) {
          return { text: "", error: "Amount must be a positive number, e.g. 250 or 250.50." };
        }
        parts.push("am=" + Number(am).toFixed(2));
      }
      var tn = (v.upiNote || "").trim();
      if (tn) parts.push("tn=" + encodeURIComponent(tn));
      parts.push("cu=INR");
      return { text: "upi://pay?" + parts.join("&") };
    }
  };

  /* ------------------------------------------------------------- contrast */

  function hexToRgb(hex) {
    var h = String(hex || "").replace("#", "");
    if (h.length === 3) h = h[0] + h[0] + h[1] + h[1] + h[2] + h[2];
    var n = parseInt(h, 16);
    if (isNaN(n)) return [0, 0, 0];
    return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
  }

  function luminance(hex) {
    var c = hexToRgb(hex).map(function (v) {
      v /= 255;
      return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
    });
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];
  }

  function contrastReport(fg, bg) {
    var lf = luminance(fg), lb = luminance(bg);
    var ratio = (Math.max(lf, lb) + 0.05) / (Math.min(lf, lb) + 0.05);
    if (lf > lb) {
      return { level: "bad", ratio: ratio,
        msg: "Inverted colours: the modules are lighter than the background. Many camera apps refuse to read this. Use a dark foreground on a light background." };
    }
    if (ratio < 3) {
      return { level: "bad", ratio: ratio,
        msg: "Contrast is only " + ratio.toFixed(1) + ":1. This will fail on most phones. Aim for 7:1 or higher." };
    }
    if (ratio < 7) {
      return { level: "warn", ratio: ratio,
        msg: "Contrast is " + ratio.toFixed(1) + ":1. It may scan on a good phone in good light, but it will fail on worn print or in dim shops. Aim for 7:1 or higher." };
    }
    return { level: "ok", ratio: ratio,
      msg: "Contrast is " + ratio.toFixed(1) + ":1. Safe for print and screen." };
  }

  /* -------------------------------------------------------------- reading */

  function readFields() {
    var v = {};
    var nodes = document.querySelectorAll("[data-field]");
    for (var i = 0; i < nodes.length; i++) {
      var el = nodes[i];
      v[el.getAttribute("data-field")] = el.type === "checkbox" ? el.checked : el.value;
    }
    return v;
  }

  /* ------------------------------------------------------------- renderers */

  function drawCanvas(canvas, qr, count, size, margin, fg, bg) {
    var total = count + margin * 2;
    var dpr = 1;
    canvas.width = size;
    canvas.height = size;
    var ctx = canvas.getContext("2d");
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, size, size);
    ctx.fillStyle = fg;
    var cell = size / total;
    for (var r = 0; r < count; r++) {
      for (var c = 0; c < count; c++) {
        if (!qr.isDark(r, c)) continue;
        var x0 = Math.round((c + margin) * cell);
        var x1 = Math.round((c + margin + 1) * cell);
        var y0 = Math.round((r + margin) * cell);
        var y1 = Math.round((r + margin + 1) * cell);
        ctx.fillRect(x0, y0, x1 - x0, y1 - y0);
      }
    }
    return dpr;
  }

  function buildSvg(qr, count, size, margin, fg, bg) {
    var total = count + margin * 2;
    var d = [];
    for (var r = 0; r < count; r++) {
      var runStart = -1;
      for (var c = 0; c <= count; c++) {
        var dark = c < count && qr.isDark(r, c);
        if (dark && runStart < 0) runStart = c;
        if (!dark && runStart >= 0) {
          d.push("M" + (runStart + margin) + " " + (r + margin) + "h" + (c - runStart) + "v1h-" + (c - runStart) + "z");
          runStart = -1;
        }
      }
    }
    return '<?xml version="1.0" encoding="UTF-8"?>\n' +
      '<svg xmlns="http://www.w3.org/2000/svg" width="' + size + '" height="' + size + '" ' +
      'viewBox="0 0 ' + total + " " + total + '" shape-rendering="crispEdges">' +
      '<rect width="' + total + '" height="' + total + '" fill="' + bg + '"/>' +
      '<path fill="' + fg + '" d="' + d.join("") + '"/>' +
      "</svg>";
  }

  /* ---------------------------------------------------------------- render */

  function setStatus(el, level, text) {
    el.textContent = text || "";
    el.className = "qr-status" + (text ? " qr-status-" + level : "");
    el.style.display = text ? "block" : "none";
  }

  function render() {
    var built;
    try {
      built = builders[state.type](readFields());
    } catch (e) {
      built = { text: "", error: "Could not build the QR data." };
    }

    var errBox = $("qr-error");
    var canvas = $("qr-canvas");
    var empty = $("qr-empty");
    var payloadBox = $("qr-payload");

    setStatus(errBox, "bad", built.error || "");

    if (!built.text) {
      current = null;
      canvas.style.display = "none";
      empty.style.display = "flex";
      toggleButtons(true);
      payloadBox.textContent = "";
      $("qr-payload-wrap").style.display = "none";
      $("qr-meta").textContent = "";
      return;
    }

    var qr;
    try {
      qr = qrcode(0, state.ecl);
      qr.addData(built.text);
      qr.make();
    } catch (e) {
      current = null;
      canvas.style.display = "none";
      empty.style.display = "flex";
      toggleButtons(true);
      setStatus(errBox, "bad",
        "That is too much data for one QR code at error correction " + state.ecl +
        ". Shorten the content, or switch to level L.");
      return;
    }

    var count = qr.getModuleCount();
    current = { text: built.text, qr: qr, count: count };

    empty.style.display = "none";
    canvas.style.display = "block";
    toggleButtons(false);
    drawCanvas(canvas, qr, count, state.size, state.margin, state.fg, state.bg);

    $("qr-payload-wrap").style.display = "block";
    payloadBox.textContent = built.text;

    var version = (count - 17) / 4;
    $("qr-meta").textContent =
      "Version " + version + " · " + count + " × " + count + " modules · error correction " +
      state.ecl + " · " + state.size + " × " + state.size + " px";

    var cr = contrastReport(state.fg, state.bg);
    setStatus($("qr-contrast"), cr.level, cr.level === "ok" ? "" : cr.msg);
    $("qr-contrast-ok").textContent = cr.level === "ok" ? cr.msg : "";
  }

  function toggleButtons(disabled) {
    ["qr-dl-png", "qr-dl-svg", "qr-copy-data", "qr-copy-img"].forEach(function (id) {
      var b = $(id);
      if (b) b.disabled = !!disabled;
    });
  }

  /* --------------------------------------------------------------- actions */

  function filename(ext) {
    return "unotag-qr-" + state.type + "." + ext;
  }

  function triggerDownload(blob, name) {
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url;
    a.download = name;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    setTimeout(function () { URL.revokeObjectURL(url); }, 4000);
  }

  function flash(btn, label) {
    var old = btn.textContent;
    btn.textContent = label;
    setTimeout(function () { btn.textContent = old; }, 1600);
  }

  function downloadPng() {
    if (!current) return;
    var c = document.createElement("canvas");
    drawCanvas(c, current.qr, current.count, state.size, state.margin, state.fg, state.bg);
    if (c.toBlob) {
      c.toBlob(function (blob) { triggerDownload(blob, filename("png")); }, "image/png");
    } else {
      var a = document.createElement("a");
      a.href = c.toDataURL("image/png");
      a.download = filename("png");
      a.click();
    }
  }

  function downloadSvg() {
    if (!current) return;
    var svg = buildSvg(current.qr, current.count, state.size, state.margin, state.fg, state.bg);
    triggerDownload(new Blob([svg], { type: "image/svg+xml;charset=utf-8" }), filename("svg"));
  }

  function copyData(btn) {
    if (!current) return;
    var done = function () { flash(btn, "Copied"); };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(current.text).then(done, function () { fallbackCopy(current.text); done(); });
    } else {
      fallbackCopy(current.text);
      done();
    }
  }

  function fallbackCopy(text) {
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand("copy"); } catch (e) {}
    document.body.removeChild(ta);
  }

  function copyImage(btn) {
    if (!current) return;
    if (!(window.ClipboardItem && navigator.clipboard && navigator.clipboard.write)) {
      flash(btn, "Not supported — use Download PNG");
      return;
    }
    var c = document.createElement("canvas");
    drawCanvas(c, current.qr, current.count, state.size, state.margin, state.fg, state.bg);
    c.toBlob(function (blob) {
      navigator.clipboard.write([new window.ClipboardItem({ "image/png": blob })])
        .then(function () { flash(btn, "Copied"); },
              function () { flash(btn, "Copy blocked — use Download PNG"); });
    }, "image/png");
  }

  /* ------------------------------------------------------------------ init */

  function selectType(type) {
    state.type = type;
    var tabs = document.querySelectorAll(".qr-tab");
    for (var i = 0; i < tabs.length; i++) {
      var on = tabs[i].getAttribute("data-type") === type;
      tabs[i].classList.toggle("is-active", on);
      tabs[i].setAttribute("aria-selected", on ? "true" : "false");
    }
    var panels = document.querySelectorAll(".qr-panel");
    for (var j = 0; j < panels.length; j++) {
      panels[j].hidden = panels[j].getAttribute("data-panel") !== type;
    }
    var first = document.querySelector('.qr-panel[data-panel="' + type + '"] input, .qr-panel[data-panel="' + type + '"] textarea');
    if (first && window.matchMedia && window.matchMedia("(min-width:900px)").matches) first.focus();
    render();
  }

  function init() {
    var tabs = document.querySelectorAll(".qr-tab");
    for (var i = 0; i < tabs.length; i++) {
      (function (t) {
        t.addEventListener("click", function () { selectType(t.getAttribute("data-type")); });
      })(tabs[i]);
    }

    var fields = document.querySelectorAll("[data-field]");
    for (var j = 0; j < fields.length; j++) {
      fields[j].addEventListener("input", render);
      fields[j].addEventListener("change", render);
    }

    $("qr-size").addEventListener("change", function () { state.size = +this.value; render(); });
    $("qr-margin").addEventListener("input", function () {
      state.margin = +this.value;
      $("qr-margin-val").textContent = state.margin + (state.margin === 1 ? " module" : " modules");
      render();
    });
    $("qr-ecl").addEventListener("change", function () {
      state.ecl = this.value;
      $("qr-ecl-note").textContent = ECL_NOTES[this.value];
      render();
    });
    $("qr-fg").addEventListener("input", function () { state.fg = this.value; render(); });
    $("qr-bg").addEventListener("input", function () { state.bg = this.value; render(); });
    $("qr-reset-colors").addEventListener("click", function () {
      state.fg = "#0E1B33"; state.bg = "#FFFFFF";
      $("qr-fg").value = state.fg; $("qr-bg").value = state.bg;
      render();
    });

    $("qr-dl-png").addEventListener("click", downloadPng);
    $("qr-dl-svg").addEventListener("click", downloadSvg);
    $("qr-copy-data").addEventListener("click", function () { copyData(this); });
    $("qr-copy-img").addEventListener("click", function () { copyImage(this); });

    $("qr-ecl-note").textContent = ECL_NOTES[state.ecl];
    $("qr-margin-val").textContent = state.margin + " modules";
    selectType("url");
  }

  var ECL_NOTES = {
    L: "Level L recovers about 7% damage. Smallest code, most data — fine for screens and clean paper.",
    M: "Level M recovers about 15% damage. The usual default: a good balance of size and durability.",
    Q: "Level Q recovers about 25% damage. Use on cartons, labels and anything that gets handled.",
    H: "Level H recovers about 30% damage. Largest code, least data — for harsh surfaces or a centred logo."
  };

  // Expose the payload builders so automated checks can verify encoding.
  window.UnotagQR = { build: function (type, values) { return builders[type](values); } };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
