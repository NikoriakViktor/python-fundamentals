(() => {
  const root = document.getElementById("dispatch-quiz").attachShadow({mode: "open"});
  const t = (uk, en) => document.documentElement.lang === "uk" ? uk : en;
  const cases = [
    {
      title: t("Синій шарф", "The blue scarf"),
      data: t("Марта · Олег · Ірина · Тарас · Олена · ?", "Marta · Oleh · Iryna · Taras · Olena · ?"),
      question: t("Імена йдуть у порядку дзвінків. Чи можна сказати, що Софії немає?",
                  "Names appear in call order. Can we rule out Sofia?"),
      choices: [t("Так", "Yes"), t("Ще ні", "Not yet")], correct: 1,
      hint: t("Прикрий останню картку. Чи змінилися б перші п’ять, якби там була Софія?",
              "Cover the last card. If it said Sofia, would the first five change?"),
      why: t("Остання картка належить Богдану. Лише тепер лінійний пошук виключив Софію.",
             "The last card says Bohdan. Only now has the linear scan ruled out Sofia.")
    },
    {
      title: t("Час поїздки", "Departure time"),
      data: "425 · 510 · 612 · 700 · 845 · 930 · 1035 · 1120 · 1210 · 1290 · 1375",
      question: t("Час відсортовано. Посередині 930. Де шукати 18:40 (1120)?",
                  "Minutes are sorted. The middle is 930. Where can 18:40 (1120) be?"),
      choices: [t("Ліворуч", "Left"), t("Праворуч", "Right")], correct: 1,
      hint: t("Який найбільший час можливий ліворуч від 930?", "How late could any entry to the left of 930 be?"),
      why: t("Ліворуч усі часи не пізніші за 930. Бінарний пошук залишає праву частину.",
             "Nothing to the left is later than 930. Binary search keeps the right side.")
    },
    {
      title: t("Ваучер на 500", "Voucher for 500"),
      data: "120 · 380 · 410",
      question: t("Крайні суми дають 530. Яку можна відкинути?", "The ends total 530. Which fare can you discard?"),
      choices: ["410", "120", t("Обидві", "Both")], correct: 0,
      hint: t("Який найдешевший партнер є для 410?", "What is the cheapest partner for 410?"),
      why: t("410 завелика навіть із 120. Посунь правий вказівник і отримаєш 120 + 380.",
             "Even 120 is too much with 410. Move the right pointer and you get 120 + 380.")
    },
    {
      title: t("Зміна водія", "Driver shift"),
      data: "[9 · 1 · 8] · 7",
      question: t("У перші три години було 18 поїздок. Скільки буде після зсуву на годину?",
                  "The first three hours total 18. What is the total one hour later?"),
      choices: ["24", "25", "16"], correct: 2,
      hint: t("Яка година вибула? Яка додалася?", "Which hour left? Which one came in?"),
      why: t("18 − 9 + 7 = 16. Ковзне вікно зберігає години поспіль.",
             "18 − 9 + 7 = 16. A sliding window keeps the hours consecutive.")
    },
    {
      title: t("Шухляда 0", "Drawer 0"),
      data: "0 → [1120, 1128]",
      question: t("1136 % 8 = 0. Скільки карток порівняємо, шукаючи 1136?",
                  "1136 % 8 = 0. How many cards do we compare looking for 1136?"),
      choices: ["0", "1", "2"], correct: 2,
      hint: t("Остача вказує шухляду. Що написано на кожній картці?", "The remainder picks a drawer. What does each card say?"),
      why: t("Перевірили обидві картки. Колізія привела до того самого кошика, але ключа 1136 там немає.",
             "We checked both cards. A collision led to the same bucket, but key 1136 is missing.")
    }
  ];
  root.innerHTML = `
    <style>
      * {box-sizing:border-box}
      button {font:600 15px system-ui;cursor:pointer;padding:10px 14px;border:1px solid #2f6355;
        border-radius:12px;background:white;color:#184a3c;min-height:44px}
      button:focus-visible {outline:3px solid #cf7108;outline-offset:2px}
      #open,#next {background:#184a3c;color:white}
      dialog {width:min(95vw,32rem);max-height:90vh;overflow:auto;padding:1.25rem;
        background:#fffaf0;color:#1b3932;border:0;border-radius:18px;font:16px/1.5 system-ui}
      dialog::backdrop {background:#0f2437a8}
      header,div {display:flex;flex-wrap:wrap;gap:.6rem;align-items:center}
      header {justify-content:space-between}
      h2 {font-size:1.3rem}
      #data {padding:.8rem;background:white;border-left:4px solid #27735c;font-variant-numeric:tabular-nums}
      output {display:block;margin:1rem 0}
    </style>
    <button id="open">${t("5 рішень диспетчерки", "5 dispatch decisions")}</button>
    <dialog aria-labelledby="title">
      <header><strong></strong><button id="close">${t("Закрити", "Close")}</button></header>
      <h2 id="title" tabindex="-1"></h2><p id="data"></p><p id="question"></p>
      <div></div><output aria-live="polite"></output><button id="next" hidden></button>
    </dialog>`;
  const get = selector => root.querySelector(selector);
  const modal = get("dialog");
  const next = get("#next");
  let index = 0;
  function render() {
    const item = cases[index];
    get("strong").textContent = (index + 1) + " / " + cases.length;
    get("h2").textContent = item.title;
    get("#data").textContent = item.data;
    get("#question").textContent = item.question;
    get("output").textContent = "";
    next.hidden = true;
    next.textContent = index === cases.length - 1 ? t("Ще раз", "Restart") : t("Далі", "Next");
    get("div").replaceChildren(...item.choices.map((label, i) => {
      const button = document.createElement("button");
      button.textContent = label;
      button.onclick = () => {
        const correct = i === item.correct;
        get("output").textContent = correct ? item.why : item.hint;
        next.hidden = !correct;
      };
      return button;
    }));
    get("h2").focus();
  }
  get("#open").onclick = () => { modal.showModal(); render(); };
  get("#close").onclick = () => modal.close();
  next.onclick = () => { index = (index + 1) % cases.length; render(); };
})();
