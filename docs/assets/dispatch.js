(() => {
  const root = document.getElementById("dispatch").attachShadow({mode: "open"});
  const t = (uk, en) => document.documentElement.lang === "uk" ? uk : en;
  const registry = [
    {name: t("Велосипед", "Bike"), fare: 25},
    {name: t("Дрон", "Drone"), fare: null},
    {name: t("Поштомат", "Locker"), fare: 15},
    {name: t("Самовивіз", "Pickup"), fare: 0}
  ];
  root.innerHTML = `
    <style>
      section {background:#fffaf0;color:#193930;border:1px solid #aac1b7;border-radius:16px;
        margin:1rem auto;padding:1rem;max-width:36rem;font:16px/1.5 system-ui}
      label,output {display:block;margin-top:.8rem}
      button {font:inherit;color:white;background:#205347;cursor:pointer;border:0;
        border-radius:9px;padding:.6rem;margin:.25rem;min-height:44px}
      input {accent-color:#205347;width:1.2rem;height:1.2rem;vertical-align:middle}
    </style>
    <section>
      <strong>${t("Каса «Смачно» · репетиція", "Smachno · practice till")}</strong>
      <p>${t("Вибери дрон. Які кнопки залишаться, якщо приховати абстрактні класи?",
             "Try Drone. Which buttons will remain if you hide abstract classes?")}</p>
      <div></div>
      <label><input type="checkbox"> ${t("Приховати абстрактні класи", "Hide abstract classes")}</label>
      <output></output>
    </section>`;
  const filter = root.querySelector("input");
  const result = root.querySelector("output");
  function render() {
    const menu = registry.filter(item => !filter.checked || item.fare !== null);
    root.querySelector("div").replaceChildren(...menu.map(({name, fare}) => {
      const button = document.createElement("button");
      button.type = "button";
      button.textContent = name;
      button.onclick = () => {
        result.textContent = fare === null
          ? t("TypeError — у Drone метод fare() досі абстрактний.",
              "TypeError — Drone still has an abstract fare() method.")
          : name + " · " + fare + t(" грн", " UAH");
      };
      return button;
    }));
    result.textContent = t("Кнопок у меню — ", "Menu buttons — ") + menu.length +
      t(". Класів у реєстрі — ", ". Registered classes — ") + registry.length;
  }
  filter.onchange = render;
  render();
})();
