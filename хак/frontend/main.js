// frontend/main.js

// Имитация поиска по сайту: какие страницы за что отвечают
const SITE_INDEX = [
  {
    title: "Главная",
    url: "index.html",
    text: "поступить в желаемый университет контакты q.inst",
  },
  {
    title: "Университеты",
    url: "universities.html",
    text: "список университетов кбту uib muit aitu информационные системы программы",
  },
  {
    title: "МУИТ — обзор",
    url: "muit.html",
    text: "международный университет информационных технологий история достижения общая информация муит",
  },
  {
    title: "МУИТ — академическая программа",
    url: "muit-program.html",
    text: "академическая программа комбинации предметов физика математика информатика творческий экзамен направления",
  },
  {
    title: "МУИТ — поступление",
    url: "muit-admission.html",
    text: "поступление перечень документов сроки подачи гранты и скидки",
  },
  {
    title: "МУИТ — международное сотрудничество",
    url: "muit-international.html",
    text: "международные программы европа азия америка академическая мобильность обмен",
  },
  {
    title: "Моя программа",
    url: "program.html",
    text: "сравнение программ информационные системы втипо рим аиу критерии престиж практика стоимость гранты",
  },
];

function handleGlobalSearch() {
  const input = document.getElementById("global-search");
  if (!input) return;

  const q = input.value.trim().toLowerCase();
  if (!q) return;

  const matches = SITE_INDEX.filter((page) => page.text.toLowerCase().includes(q));

  if (matches.length === 0) {
    alert("На сайте нет такой информации. Попробуйте сформулировать по-другому.");
    return;
  }

  if (matches.length === 1) {
    window.location.href = matches[0].url;
    return;
  }

  const names = matches.map((m) => "• " + m.title).join("\n");
  alert("Информация найдена в разделах:\n\n" + names + "\n\nОткроем первый из них.");
  window.location.href = matches[0].url;
}

document.addEventListener("DOMContentLoaded", () => {
  // Подсветка активного пункта меню
  const path = window.location.pathname;
  const navLinks = document.querySelectorAll("nav a");
  navLinks.forEach((link) => {
    const href = link.getAttribute("href");
    if (path.endsWith(href)) {
      link.classList.add("active");
    }
  });

  // Аккордеоны (если есть)
  document.querySelectorAll(".accordion-header").forEach((header) => {
    header.addEventListener("click", () => {
      const item = header.closest(".accordion-item");
      item.classList.toggle("open");
    });
  });

  // Глобальный поиск
  const searchInput = document.getElementById("global-search");
  if (searchInput) {
    searchInput.addEventListener("keydown", (e) => {
      if (e.key === "Enter") {
        handleGlobalSearch();
      }
    });
  }
});
