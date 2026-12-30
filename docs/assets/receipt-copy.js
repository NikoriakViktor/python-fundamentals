(() => {
  const root = document.getElementById("receipt-copy").attachShadow({mode: "open"});
  const t = (uk, en) => document.documentElement.lang === "uk" ? uk : en;
  root.innerHTML = `
    <style>
      section {margin:1.25rem auto;padding:1rem;max-width:38rem;background:#fffaf0;
        color:#173f34;border:1px solid #adc9bf;border-radius:16px;font:16px/1.5 system-ui}
      output {display:block;background:white;padding:.8rem;border-left:4px solid #246151}
      button {border:1px solid #205347;border-radius:8px;font:inherit;background:#205347;
        color:white;cursor:pointer;padding:.6rem;margin:.2rem;min-height:44px}
      button:last-child {background:white;color:#205347}
      button:disabled {cursor:default;opacity:.55}
      button:focus-visible {outline:3px solid #be6800;outline-offset:2px}
    </style>
    <section>
      <strong>${t("Навчальна каса · вечеря №7", "Practice till · dinner #7")}</strong>
      <p>${t("Оплата 180 грн підтверджена. Чек не вийшов. Ірина вставила папір. Що повториш?",
             "Payment of 180 UAH confirmed. No receipt came out. Iryna has loaded paper. What will you repeat?")}</p>
      <div>
        <button type="button">${t("Оплатити ще раз", "Pay again")}</button>
        <button type="button">${t("Видати копію", "Issue a copy")}</button>
        <button type="button">${t("Почати спочатку", "Reset")}</button>
      </div>
      <output aria-live="polite"></output>
    </section>`;
  const [pay, copy, reset] = root.querySelectorAll("button");
  const output = root.querySelector("output");
  function show(charges, printed, message) {
    output.textContent = t("Списано ", "Charged ") + charges * 180 +
      t(" грн. Надруковано чеків — ", " UAH. Receipts printed — ") + printed + ". " + message;
    pay.disabled = copy.disabled = printed > 0;
    if (printed) reset.focus();
  }
  pay.onclick = () => show(2, 1, t("Два списання за одну вечерю. Який крок зайвий?",
    "Two charges for one dinner. Which step was unnecessary?"));
  copy.onclick = () => show(1, 1, t("Принтер отримав готовий чек. Оплата залишилася одна.",
    "The printer received the existing receipt. There is still just one charge."));
  reset.onclick = () => {
    show(1, 0, "");
    pay.focus();
  };
  show(1, 0, "");
})();
