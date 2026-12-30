(() => {
  const host = document.getElementById("repeat-order");
  const root = host.attachShadow({mode: "open"});
  const t = (uk, en) => document.documentElement.lang === "uk" ? uk : en;
  root.innerHTML = `
    <style>
      * {box-sizing:border-box}
      .kitchen {max-width:34rem;margin:1.4rem auto;border:1px solid #bbcbbf;
        border-radius:18px;overflow:hidden;background:#fffbf2;color:#193e32;font:16px/1.45 system-ui}
      header {padding:1rem;background:#173f34;color:white;font-weight:bold}
      p,details {margin:1rem}
      .actions {display:flex;flex-wrap:wrap;gap:.55rem;padding:0 1rem 1rem}
      button {min-height:44px;border-radius:11px;border:1px solid #456651;padding:.5rem .7rem;
        font:inherit;background:white;color:#173f34;cursor:pointer}
      #new {background:#173f34;color:white}
      summary {cursor:pointer}
      :focus-visible {outline:3px solid #bd460e;outline-offset:2px}
      output {display:block;background:#f3ead6;padding:1rem;overflow-wrap:anywhere}
      #slips {max-height:9rem;overflow:auto;margin:0 0 .8rem;padding:0;list-style:none}
      li {border-bottom:1px dashed #a39982;padding:.25rem}
      strong {display:block}
    </style>
    <div class="kitchen">
      <header>${t("Смачно · Екран кухні", "Smachno · Kitchen screen")}</header>
      <p>${t("Максим надіслав талон №40. Що приготує кухня, якщо він надішле його ще раз? А якщо Ірина підтвердить такий самий обід для себе?", "Maksym sent ticket 40. What will the kitchen make if he sends it again? What if Iryna confirms the same lunch for herself?")}</p>
      <div class="actions">
        <button id="resend">${t("Знову надіслати №40", "Resend 40")}</button>
        <button id="new">${t("Підтвердити нове замовлення", "Confirm a new order")}</button>
        <button id="reset">${t("Спочатку", "Reset")}</button>
      </div>
      <output aria-live="polite">
        <ul id="slips"></ul>
        <span id="counts"></span>
        <strong id="total"></strong>
      </output>
      <details>
        <summary>${t("Підказка Максима", "Maksym’s hint")}</summary>
        ${t("Звір номери талонів. Щоразу, коли надходить повідомлення, чи обов’язково з’являється новий номер?", "Compare ticket numbers. Does every message introduce a new number?")}
      </details>
    </div>`;
  const find = selector => root.querySelector(selector);
  const orders = new Map();
  let messages = 0;
  function receive(id) {
    messages++;
    if (!orders.has(id)) {
      orders.set(id, 95);
      const row = document.createElement("li");
      row.textContent = "№" + id + t(" · Борщ · 95 грн", " · Borscht · 95 UAH");
      find("#slips").append(row);
      find("#slips").scrollTop = find("#slips").scrollHeight;
    }
    const due = [...orders.values()].reduce((sum, amount) => sum + amount, 0);
    find("#counts").textContent = t("Повідомлень ", "Messages ") + messages
      + t(" · Замовлень ", " · Orders ") + orders.size
      + t(" · Різних цін ", " · Distinct prices ") + new Set(orders.values()).size;
    find("#total").textContent = t("Разом ", "Total ") + due + t(" грн", " UAH");
  }
  find("#resend").onclick = () => receive(40);
  find("#new").onclick = () => receive(40 + orders.size);
  find("#reset").onclick = () => {
    orders.clear();
    find("#slips").replaceChildren();
    messages = 0;
    receive(40);
  };
  receive(40);
})();
