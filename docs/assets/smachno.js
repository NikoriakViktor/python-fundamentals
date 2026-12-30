(() => {
  const host = document.getElementById("smachno");
  const t = (uk, en) => document.documentElement.lang === "uk" ? uk : en;
  const items = [
    {name: t("Борщ", "Borscht"), price: 95, qty: 2},
    {name: t("Узвар", "Uzvar"), price: 40, qty: 1}
  ];
  const root = host.attachShadow({mode: "open"});
  root.innerHTML = `
    <style>
      * {box-sizing:border-box}
      .basket {margin:1.5rem auto;max-width:31rem;border-radius:18px;background:#fffbf2;
        color:#193e32;border:1px solid #d7dfd6;font:16px/1.45 system-ui;overflow:hidden}
      header,.row,footer {display:flex;align-items:center;justify-content:space-between;gap:.5rem;padding:1rem}
      header {background:#173f34;color:white;font-size:1.25rem}
      small {display:block;font-size:.85rem}
      p {margin:1rem}
      .row {border-bottom:1px dashed #bfcabe;flex-wrap:wrap}
      .stepper {display:flex;align-items:center;gap:.65rem;font-variant-numeric:tabular-nums}
      button {background:#fff;color:#173f34;border:1px solid #779687;font:inherit;
        min-width:44px;min-height:44px;border-radius:12px;cursor:pointer;padding:.4rem .6rem}
      button:focus-visible {outline:3px solid #b94611;outline-offset:2px}
      button:disabled {opacity:.45;cursor:default}
      #check {background:#173f34;color:white}
      #answer {display:block;white-space:pre-wrap;padding:1rem;background:#f2e9d6;
        font:normal .92rem/1.65 monospace;overflow-wrap:anywhere}
      #answer:empty {display:none}
      footer {flex-wrap:wrap}
    </style>
    <div class="basket">
      <header><strong>${t("Смачно", "Smachno")}</strong><small>${t("Столик 7", "Table 7")}</small></header>
      <p>${t("На кухні бачать два рядки. Яке число має бути на значку порцій? Зміни замовлення й перевір свій прогноз.", "The kitchen starts with two lines. What should the portion badge show? Change the order and check your prediction.")}</p>
      ${items.map(({name, price}) => `
        <div class="row">
          <div><strong>${name}</strong><small>${price} ${t("грн", "UAH")}</small></div>
          <div class="stepper">
            <button aria-label="${t("Зменшити", "Decrease")} ${name}">−</button>
            <strong></strong>
            <button aria-label="${t("Додати", "Add")} ${name}">+</button>
          </div>
        </div>`).join("")}
      <footer>
        <button id="check">${t("Звірити з кухнею", "Check with the kitchen")}</button>
        <button id="reset">${t("Спочатку", "Reset")}</button>
      </footer>
      <output id="answer" aria-live="polite"></output>
    </div>`;
  const answer = root.querySelector("#answer");
  const steppers = root.querySelectorAll(".stepper");
  function render() {
    answer.textContent = "";
    steppers.forEach((step, i) => {
      step.querySelector("strong").textContent = items[i].qty;
      step.firstElementChild.disabled = items[i].qty === 0;
    });
  }
  steppers.forEach((step, i) => {
    step.firstElementChild.onclick = () => { items[i].qty--; render(); };
    step.lastElementChild.onclick = () => { items[i].qty++; render(); };
  });
  root.querySelector("#reset").onclick = () => {
    items[0].qty = 2;
    items[1].qty = 1;
    render();
  };
  root.querySelector("#check").onclick = () => {
    const lines = items.filter(item => item.qty > 0);
    const portions = lines.reduce((n, item) => n + item.qty, 0);
    const total = lines.reduce((n, item) => n + item.qty * item.price, 0);
    answer.textContent = [
      ...lines.map(item => item.name + " × " + item.qty),
      "len(cart) → " + portions,
      "len(list(cart)) → " + lines.length,
      "bool(cart) → " + (portions ? "True" : "False"),
      t("Разом ", "Total ") + total + t(" грн", " UAH")
    ].join("\n");
  };
  render();
})();
