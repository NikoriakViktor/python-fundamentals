(() => {
  const root = document.getElementById("rates").attachShadow({mode: "open"});
  const t = (uk, en) => document.documentElement.lang === "uk" ? uk : en;
  root.innerHTML = `
    <style>
      * {box-sizing:border-box}
      .lab {margin:1.5rem auto;max-width:36rem;color:#173f34;background:#fffbf2;
        border:1px solid #c6d7cc;border-radius:18px;overflow:hidden;font:16px/1.5 system-ui}
      header {background:#173f34;color:white;font-weight:bold;padding:1rem}
      .body {padding:1rem}
      input,select,button {min-height:44px;font:inherit;border:1px solid #638374;
        border-radius:10px;color:inherit;background:white;padding:.4rem;max-width:100%}
      label {display:block;margin:.8rem 0}
      select {display:block;width:100%}
      input {width:6rem}
      button {background:#173f34;color:white;padding:.55rem .9rem;cursor:pointer}
      :focus-visible {outline:3px solid #bf5004;outline-offset:2px}
      output {display:grid;grid-template-columns:1fr 1fr;gap:.6rem}
      output div {background:#ece5cf;padding:.7rem;border-radius:12px}
      strong,small {display:block}
      strong {font-size:1.35rem}
      #note {margin:.6rem 0;color:#7c3914}
    </style>
    <div class="lab">
      <header>${t("Смачно + Таксі · Два тарифи","Smachno + Taxi · Two tariffs")}</header>
      <div class="body">
        ${t("Подача 40 грн, мінімум 80 грн. Обидві ставки спочатку по 12 грн/км. Чи зміниться денна, якщо записати нічну?", "Pickup costs 40 UAH. Minimum fare 80 UAH. Both rates start at 12 UAH/km. Will editing the night rate change the day rate?")}
        <label>${t("Де зберігати ставку?", "Where should the rate live?")}
          <select id="mode">
            <option value="shared">${t("Спільно · self.value", "Shared · self.value")}</option>
            <option value="separate">${t("Окремо · obj._per_km", "Separate · obj._per_km")}</option>
          </select>
        </label>
        <label>${t("Нічна ставка, грн/км", "Night rate, UAH/km")}
          <input type="number" id="rate" value="18" step="1">
        </label>
        <button id="save">${t("Записати нічну ставку", "Save night rate")}</button>
        <label>${t("Відстань, км", "Distance, km")}
          <select id="km">${[2,3,4,10,25].map(n => '<option>' + n + '</option>').join("")}</select>
        </label>
        <output aria-live="polite">
          <div>${t("День", "Day")}<small id="dayRate"></small><strong id="day"></strong></div>
          <div>${t("Ніч", "Night")}<small id="nightRate"></small><strong id="night"></strong></div>
        </output>
        <div id="note" role="status"></div>
        <small>${t("Зміна режиму починає дослід заново. Вводь цілі ставки від 1 до 999.", "Changing modes restarts the test. Enter whole rates from 1 to 999.")}</small>
      </div>
    </div>`;
  const get = id => root.getElementById(id);
  let day, night;
  function draw() {
    for (const [key, card] of [["day", day], ["night", night]]) {
      get(key + "Rate").textContent = card.rate + t(" грн/км", " UAH/km");
      get(key).textContent = Math.max(80, 40 + card.rate * Number(get("km").value)) + t(" грн", " UAH");
    }
  }
  function reset() {
    day = {rate: 12};
    night = get("mode").value === "shared" ? day : {rate: 12};
    get("note").textContent = "";
    draw();
  }
  get("save").onclick = () => {
    const rate = Number(get("rate").value);
    if (!Number.isInteger(rate) || rate < 1 || rate > 999) {
      get("note").textContent = t("Відхилено. Попередні ставки збережені.", "Rejected. Both rates are unchanged.");
      return;
    }
    night.rate = rate;
    get("note").textContent = get("mode").value === "shared"
      ? t("Обидві картки читають одне число.", "Both cards read one stored number.")
      : t("Денна ставка зберігається окремо.", "The day rate has its own storage.");
    draw();
  };
  get("km").onchange = draw;
  get("mode").onchange = reset;
  reset();
})();
