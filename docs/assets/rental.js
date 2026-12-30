(() => {
  const root = document.getElementById("rental");
  const t = (uk, en) => document.documentElement.lang === "uk" ? uk : en;
  root.innerHTML = `
    <fieldset style="margin:1rem 0;border:1px solid #8195ab;border-radius:12px;padding:1rem;min-width:0">
      <legend><strong>${t("Два ключі до сеансу", "Two keys before the film")}</strong></legend>
      <p>${t("Анна обрала синю. Чи згодні ви з нею, якщо врахувати оренду?", "Anna picked blue. Do you agree once you include the hire fee?")}</p>
      <p>${t("Синя", "Blue")} · 300 UAH + 6 ${t("л/100 км","L/100 km")}<br>
      ${t("Біла", "White")} · 200 UAH + 8 ${t("л/100 км","L/100 km")}</p>
      <label>${t("Маршрут", "Route")} · <b id="distance"></b>
        <input style="display:block;width:100%" id="km" type="range" min="0" max="240" step="1" value="40">
      </label>
      <label>${t("Бензин", "Petrol")} · <b id="price"></b>
        <input style="display:block;width:100%" id="rate" type="range" min="25" max="100" step="1" value="50">
      </label>
      <details><summary style="cursor:pointer">${t("Підказка Максима", "Maksym’s hint")}</summary>
        ${t("Скільки літрів можна купити за додаткові 100 гривень?", "How many litres could you buy with the extra 100 UAH?")}
      </details>
      <button type="button" style="margin:.8rem 0;padding:.5rem .8rem;cursor:pointer">${t("Перевірити прогноз", "Check prediction")}</button>
      <output style="display:block" aria-live="polite"></output>
    </fieldset>`;
  const find = selector => root.querySelector(selector);
  const km = find("#km"), rate = find("#rate"), result = find("output");
  function update() {
    find("#distance").textContent = km.value + t(" км", " km");
    find("#price").textContent = rate.value + t(" грн/л", " UAH/L");
    result.textContent = "";
  }
  root.addEventListener("input", update);
  find("button").addEventListener("click", () => {
    const blue = 30000 + 6 * km.value * rate.value;
    const white = 20000 + 8 * km.value * rate.value;
    const winner = blue === white ? t("Порівну", "Tie")
      : blue < white ? t("Вигідніша синя", "Blue costs less") : t("Вигідніша біла", "White costs less");
    result.textContent = t("Синя", "Blue") + " " + (blue / 100).toFixed(2) + " UAH · "
      + t("Біла", "White") + " " + (white / 100).toFixed(2) + " UAH. " + winner + ".";
  });
  update();
})();
