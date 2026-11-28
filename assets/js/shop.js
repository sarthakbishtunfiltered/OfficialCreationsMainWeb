/* Official Creations: guest checkout. No accounts, no fake payments.
   Prices shown here are for display; the backend must price the order itself from its own catalogue. */
(function () {
  "use strict";
  var node = document.getElementById("oc-catalogue");
  var form = document.getElementById("co-form");
  if (!node || !form) return;
  var cat = JSON.parse(node.textContent);
  var byId = {}; cat.categories.forEach(function (c) { byId[c.id] = c; });
  var money = function (n) { return "₹" + Number(n).toLocaleString("en-IN"); };
  var el = function (id) { return document.getElementById(id); };
  var svcBox = el("co-services"), msg = form.querySelector(".form-msg");
  var state = { cat: null, svc: null };

  function summary() {
    var c = state.cat ? byId[state.cat] : null;
    el("sum-cat").textContent = c ? c.name : "Not chosen";
    el("sum-svc").textContent = state.svc || "Not chosen";
    el("sum-price").textContent = c ? money(c.price) : "–";
    el("sum-total").textContent = c ? money(c.price) + (cat.billing ? " (" + cat.billing + ")" : "") : "–";
  }

  function renderServices() {
    svcBox.innerHTML = "";
    var c = state.cat ? byId[state.cat] : null;
    if (!c) { svcBox.innerHTML = '<p class="muted">Choose a category first.</p>'; return; }
    c.services.concat(["Custom or not listed"]).forEach(function (s, i) {
      var l = document.createElement("label"); l.className = "choice plain";
      var inp = document.createElement("input"); inp.type = "radio"; inp.name = "service"; inp.value = s; inp.required = true;
      inp.checked = s === state.svc;
      inp.addEventListener("change", function () { state.svc = s; summary(); });
      var sp = document.createElement("span"); sp.textContent = s;
      l.appendChild(inp); l.appendChild(sp); svcBox.appendChild(l);
    });
  }

  form.querySelectorAll('input[name="category"]').forEach(function (r) {
    r.addEventListener("change", function () { state.cat = r.value; state.svc = null; renderServices(); summary(); });
  });

  var q = new URLSearchParams(location.search), pre = q.get("category");
  if (pre && byId[pre]) {
    var r0 = form.querySelector('input[name="category"][value="' + pre + '"]');
    if (r0) { r0.checked = true; state.cat = pre; }
  }
  renderServices(); summary();

  function show(t) { msg.textContent = t; msg.classList.add("show"); }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!form.checkValidity()) { form.reportValidity(); return; }
    var d = new FormData(form), c = byId[state.cat];
    var order = {
      name: d.get("name"), email: d.get("email"), phone: d.get("phone"), business: d.get("business"),
      category: state.cat, service: state.svc, requirements: d.get("requirements"), terms_accepted: true
    };
    if (cat.payments && cat.api) {
      var btn = el("co-submit"); btn.disabled = true; show("Creating your order…");
      fetch(cat.api + "/purchases", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(order) })
        .then(function (r) { if (!r.ok) throw new Error("bad status"); return r.json(); })
        .then(function (res) {
          /* Only ever follow a payment URL on the configured payment origin. */
          var u = new URL(res.payment_url, location.href), ok = new URL(cat.pay_origin);
          if (u.origin !== ok.origin) throw new Error("unexpected payment host");
          location.href = u.href;
        })
        .catch(function () { btn.disabled = false; show("We couldn't start your order just now. Please try again, or email us at " + cat.public + "."); });
      return;
    }
    /* Payments are not open: send an order request by email. Nothing is charged. */
    var lines = [
      "ORDER REQUEST (no payment taken)", "",
      "Category: " + c.name, "Service: " + state.svc, "Price shown: " + money(c.price) + (cat.billing ? " (" + cat.billing + ")" : ""), "",
      "Name: " + order.name, "Email: " + order.email, "Phone: " + order.phone, "Business: " + order.business, "",
      "Project requirements:", order.requirements, "", "Terms, Privacy Policy and refund/cancellation policy accepted: yes"
    ];
    if (!cat.to || cat.to.indexOf("REPLACE_ME") !== -1) { show("The order email address hasn't been set up yet."); return; }
    location.href = "mailto:" + cat.to + "?subject=" + encodeURIComponent("Order request: " + c.name + " / " + state.svc) + "&body=" + encodeURIComponent(lines.join("\n"));
    show("Your email app should open with the order request ready to send. Nothing has been charged. If nothing opens, email us at " + cat.public + ".");
  });
})();
