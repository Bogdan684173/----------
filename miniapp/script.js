
// ==========================================
// 1. ПІДКЛЮЧЕННЯ TELEGRAM ТА АДАПТАЦІЯ ТЕМИ
// ==========================================

const tg = window.Telegram?.WebApp;

if (tg) {
    tg.ready();
    tg.expand();
}


// ==========================================
// АДАПТАЦІЯ КОЛЬОРІВ ПІД ТЕМУ TELEGRAM
// ==========================================

function applyTelegramTheme() {

    if (!tg) return;

    const theme = tg.colorScheme || "dark";
    const themeParams = tg.themeParams || {};

    // Визначаємо тему сторінки
    document.documentElement.dataset.telegramTheme = theme;

    // Отримуємо кольори Telegram
    const bgColor = themeParams.bg_color ||
        (theme === "light" ? "#f4f5fa" : "#1f1b2e");

    const textColor = themeParams.text_color ||
        (theme === "light" ? "#20212b" : "#ffffff");

    // Передаємо кольори в CSS
    document.documentElement.style.setProperty(
        "--bg-color",
        bgColor
    );

    document.documentElement.style.setProperty(
        "--text-color",
        textColor
    );

    // Оновлюємо колір браузерної панелі
    const themeColor = document.querySelector(
        'meta[name="theme-color"]'
    );

    if (themeColor) {
        themeColor.setAttribute("content", bgColor);
    }
}


// Застосовуємо тему під час запуску
applyTelegramTheme();


// Реагуємо на зміну теми Telegram
if (tg) {
    tg.onEvent("themeChanged", applyTelegramTheme);
}

// ==========================================
// 2. ЕЛЕМЕНТИ РОБОТА
// ==========================================

const floatingAvatar = document.getElementById("floating-avatar");
const robotMessage = document.getElementById("robot-message");
const closeMessage = document.getElementById("close-message");

// Елементи чату Ботика

const botikChat = document.getElementById("botik-chat");
const botikCloseChat = document.getElementById("botik-close-chat");
const botikChatForm = document.getElementById("botik-chat-form");
const botikChatInput = document.getElementById("botik-chat-input");
const botikChatMessages = document.getElementById("botik-chat-messages");


// Перетягування робота мишкою


// Перетягування аватарки мишкою та пальцем

if (floatingAvatar) {

    let isDragging = false;
    let hasMoved = false;

    let offsetX = 0;
    let offsetY = 0;

    floatingAvatar.addEventListener("pointerdown", function(event) {

        if (event.pointerType === "mouse" && event.button !== 0) {
            return;
        }

        isDragging = true;
        hasMoved = false;

        const rect = floatingAvatar.getBoundingClientRect();

        offsetX = event.clientX - rect.left;
        offsetY = event.clientY - rect.top;

        floatingAvatar.classList.add("dragging");

        floatingAvatar.setPointerCapture(event.pointerId);

        event.preventDefault();

    });

    floatingAvatar.addEventListener("pointermove", function(event) {

        if (!isDragging) return;

        hasMoved = true;

        let x = event.clientX - offsetX;
        let y = event.clientY - offsetY;

        x = Math.max(0, Math.min(
            x,
            window.innerWidth - floatingAvatar.offsetWidth
        ));

        y = Math.max(0, Math.min(
            y,
            window.innerHeight - floatingAvatar.offsetHeight
        ));

        floatingAvatar.style.left = x + "px";
        floatingAvatar.style.top = y + "px";

        floatingAvatar.style.right = "auto";
        floatingAvatar.style.bottom = "auto";

    });

    function stopDragging() {

        if (!isDragging) return;

        isDragging = false;

        floatingAvatar.classList.remove("dragging");

    }

    floatingAvatar.addEventListener("pointerup", stopDragging);
    floatingAvatar.addEventListener("pointercancel", stopDragging);

    floatingAvatar.addEventListener("click", function() {

        if (hasMoved) {
            hasMoved = false;
            return;
        }

        if (robotMessage) {
            robotMessage.classList.toggle("active");
        }

    });

}


// ==========================================
// 3. ЕЛЕМЕНТИ СТОРІНКИ
// ==========================================

const questText = document.getElementById("quest-text");
const questButton = document.getElementById("quest-button");
const sendQuestButton = document.getElementById("send-quest-button");

const inventoryButton = document.getElementById("inventory-button");
const inventoryList = document.getElementById("inventory-list");
const inventoryHint = document.getElementById("inventory-hint");

// Нова кнопка виконання завдання

const completeButton = document.getElementById("complete-button");
const cancelQuestButton = document.getElementById("cancel-quest-button");
const resetPlayerButton = document.getElementById("reset-player-button");
const progressPlayerButton = document.getElementById("progress-player-button");
const progressSummary = document.getElementById("progress-summary");

// Елементи рівнів та XP

const levelNumber = document.getElementById("level-number");
const xpText = document.getElementById("xp-text");
const xpProgress = document.getElementById("xp-progress");
const levelMessage = document.getElementById("level-message");

// Елементи щоденної нагороди

const dailyButton = document.getElementById("daily-button");
const dailyMessage = document.getElementById("daily-message");


// ==========================================
// ЛІЧИЛЬНИК ДІЙ ТА МІТКИ ЧАСУ
// ==========================================

// Кількість дій користувача за поточний сеанс

let clickCount = 0;

const sessionStats = document.getElementById("session-stats");


// Оновлення часу конкретної картки

function updateTimestamp(elementId) {

    const timestamp = document.getElementById(elementId);

    if (timestamp) {

        const time = new Date().toLocaleTimeString();

        timestamp.textContent = "Оновлено о " + time;

    }

}


// Реєстрація дії користувача

function registerAction(...timestampIds) {

    clickCount++;

    if (sessionStats) {

        sessionStats.textContent =
            "Усього виконано дій: " + clickCount;

    }

    timestampIds.forEach(updateTimestamp);

}


// ==========================================
// 4. СПИСОК ЗАВДАНЬ
// ==========================================

const quests = [

    {
        title: "Програміст 💻",
        text: "Інструктор пропонує спробувати себе в IT: для яких завдань програмісти можуть використовувати Python? Наведи один приклад."
    },

    {
        title: "Лікар 🩺",
        text: "Досліди професію лікаря: назви три навички, які допомагають лікарю уважно піклуватися про пацієнтів."
    },

    {
        title: "Архітектор 🏛️",
        text: "Уяви, що ти архітектор. Які три потреби людей або умови місцевості варто врахувати, проєктуючи будинок?"
    },

    {
        title: "Дизайнер 🎨",
        text: "Спробуй завдання дизайнера: добери три кольори для сайту й поясни, який настрій вони створюють."
    },

    {
        title: "Інженер ⚙️",
        text: "Уяви себе інженером: придумай пристрій, який розв'язує повсякденну проблему, і поясни, кому він допоможе."
    },

    {
        title: "Кухар 👨‍🍳",
        text: "Приміряй професію кухаря: придумай страву, назви три основні інгредієнти та поясни, для кого вона."
    },

    {
        title: "Пілот ✈️",
        text: "Досліди професію пілота: назви три навички, важливі для безпечного керування літаком."
    }

];


// ==========================================
// 5. ПРОГРЕС ГРАВЦЯ
// ==========================================

let inventory = [];

// Предмети, які можна отримати в наплічник
let currentInventory = [];

const inventoryItemsPool = [
    "💻 Ноутбук",
    "🎧 Навушники",
    "📱 Смартфон",
    "⌨️ Клавіатура",
    "🖱️ Комп'ютерна мишка",
    "📓 Блокнот",
    "✏️ Олівець",
    "🎒 Рюкзак",
    "🔦 Ліхтарик"
];

let totalXP = 0;
let completedQuestCount = 0;

let currentQuest = null;

let currentQuestCompleted = false;


// ==========================================
// 6. ЗБЕРЕЖЕННЯ ПРОГРЕСУ
// ==========================================

// Безпечна робота зі сховищем браузера

let dailyRewardDateMemory = null;

function getDailyRewardDate() {
    try {
        return localStorage.getItem("dailyRewardDate")
            || dailyRewardDateMemory;
    } catch (error) {
        console.warn("Сховище недоступне:", error);
        return dailyRewardDateMemory;
    }
}

function saveDailyRewardDate(date) {
    dailyRewardDateMemory = date;

    try {
        localStorage.setItem("dailyRewardDate", date);
    } catch (error) {
        console.warn("Не вдалося зберегти дату нагороди:", error);
    }
}


function saveProgress() {

    const progress = {

        inventory: inventory,
        totalXP: totalXP,
        completedQuestCount: completedQuestCount,

        currentQuestIndex: currentQuest
            ? quests.indexOf(currentQuest)
            : -1,

        currentQuestCompleted: currentQuestCompleted

    };

    try {

        localStorage.setItem(
            "careerGameProgress",
            JSON.stringify(progress)
        );

    } catch (error) {

        console.error("Не вдалося зберегти прогрес:", error);

    }

}


// Завантаження прогресу

function loadProgress() {

    try {

        const savedProgress = localStorage.getItem("careerGameProgress");

        if (!savedProgress) return;

        const progress = JSON.parse(savedProgress);

        if (
            Array.isArray(progress.inventory) &&
            progress.inventory.every(item => typeof item === "string")
        ) {

            inventory = progress.inventory;

        }

        if (
            Number.isInteger(progress.totalXP) &&
            progress.totalXP >= 0
        ) {

            totalXP = progress.totalXP;

        }

        if (
            Number.isInteger(progress.completedQuestCount) &&
            progress.completedQuestCount >= 0
        ) {

            completedQuestCount = progress.completedQuestCount;

        }

        if (
            Number.isInteger(progress.currentQuestIndex) &&
            progress.currentQuestIndex >= 0 &&
            progress.currentQuestIndex < quests.length
        ) {

            currentQuest = quests[progress.currentQuestIndex];

            currentQuestCompleted =
                progress.currentQuestCompleted === true;

        }

    } catch (error) {

        console.error("Не вдалося завантажити прогрес:", error);

    }

}


// ==========================================
// 7. СИСТЕМА РІВНІВ
// ==========================================

function getQuestProgress() {
    if (completedQuestCount === 0) {
        return { name: "Новачок", nextGoal: 1 };
    }
    if (completedQuestCount === 1) {
        return { name: "Початківець", nextGoal: 2 };
    }
    if (completedQuestCount <= 4) {
        return { name: "Дослідник", nextGoal: 5 };
    }
    if (completedQuestCount <= 9) {
        return { name: "Практикант", nextGoal: 10 };
    }
    return { name: "Профі-провідник", nextGoal: completedQuestCount };
}


function updateLevel() {
    const progress = getQuestProgress();
    let progressPercent = 100;
    let progressText = "Шкала завершена!";
    let remainingText = "Вищий етап досягнуто";

    if (progress.nextGoal > completedQuestCount) {
        progressPercent =
            progress.nextGoal === 0
                ? 0
                : (completedQuestCount / progress.nextGoal) * 100;
        progressText =
            completedQuestCount + " / " + progress.nextGoal + " виконаних завдань";
        remainingText =
            "До наступного етапу: " +
            (progress.nextGoal - completedQuestCount) +
            " завдання";
    }

    // Оновлюємо напис рівня

    if (levelNumber) {
        levelNumber.textContent = progress.name;
    }

    // Оновлюємо кількість досвіду

    if (xpText) {
        xpText.textContent = progressText;
    }

    // Оновлюємо шкалу прогресу

    if (xpProgress) {
        xpProgress.style.width = progressPercent + "%";
    }

    // Повідомлення про наступний рівень

    if (levelMessage) {
        levelMessage.textContent = remainingText;
    }

    if (progressSummary) {
        progressSummary.textContent =
            "Етап: " + progress.name +
            " | Виконано завдань: " + completedQuestCount;
    }
}


// ==========================================
// 8. ДОДАВАННЯ ДОСВІДУ
// ==========================================

function getLevelName(level) {
    return "Рівень " + level;
}

function addXP(amount) {

    const oldLevel = Math.floor(totalXP / 100) + 1;

    totalXP += amount;

    const newLevel = Math.floor(totalXP / 100) + 1;

    updateLevel();

    saveProgress();

    const levelCard = document.querySelector(".level-card");

    if (levelCard) {

        levelCard.classList.remove("level-up");

        void levelCard.offsetWidth;

        levelCard.classList.add("level-up");

    }

    // Перевіряємо, чи гравець отримав новий рівень

    if (newLevel > oldLevel) {

        const message =
            "🎉 Вітаю! Ти досяг рівня " +
            newLevel +
            " — " +
            getLevelName(newLevel) +
            "!";

        alert(message);

        const robotText =
            document.getElementById("robot-message-text");

        if (robotText) {

            robotText.textContent = message;

        }

    }

}


// ==========================================
// 8. ЩОДЕННА НАГОРОДА
// ==========================================

// Отримуємо сьогоднішню дату

function getTodayDate() {

    const today = new Date();

    const year = today.getFullYear();

    const month = String(today.getMonth() + 1).padStart(2, "0");

    const day = String(today.getDate()).padStart(2, "0");

    return year + "-" + month + "-" + day;

}


// Перевіряємо доступність нагороди

function updateDailyReward() {

    if (!dailyButton || !dailyMessage) return;

    const lastRewardDate = getDailyRewardDate();

    const today = getTodayDate();

    if (lastRewardDate === today) {

        dailyButton.disabled = true;

        dailyButton.textContent = "✅ Нагороду отримано";

        dailyMessage.textContent =
            "🎉 Молодець! Повертайся завтра за новою нагородою.";

    } else {

        dailyButton.disabled = false;

        dailyButton.textContent = "🎁 Забрати нагороду";

        dailyMessage.textContent =
            "Твій подарунок уже чекає!";

    }

}


// Отримання нагороди

if (dailyButton) {

    dailyButton.addEventListener("click", function() {

        registerAction("daily-timestamp", "level-timestamp");

        const today = getTodayDate();

        const lastRewardDate = getDailyRewardDate();

        if (lastRewardDate === today) {

            updateDailyReward();

            return;

        }

        // Запам'ятовуємо дату отримання

        saveDailyRewardDate(today);

        // Додаємо 25 XP

        addXP(25);

        // Оновлюємо картку

        updateDailyReward();

        // Повідомлення від робота

        const robotText =
            document.getElementById("robot-message-text");

        if (robotText) {

            robotText.textContent =
                "🎁 Вітаю! Ти отримав щоденну нагороду: +25 XP!";

        }

        alert("🎉 Щоденну нагороду отримано!\n⭐ +25 XP");

    });

}


// ==========================================
// 9. ВІДОБРАЖЕННЯ НАПЛІЧНИКА
// ==========================================

function updateInventory() {

    if (!inventoryList) return;

    inventoryList.innerHTML = "";

    inventory.forEach(function(item) {

        const li = document.createElement("li");

        li.textContent = "⭐ " + item;

        inventoryList.appendChild(li);

    });

}


// ==========================================
// 10. ВИДАЧА НОВОГО ЗАВДАННЯ
// ==========================================

if (questButton) {

    questButton.addEventListener("click", function() {

        registerAction("quest-timestamp");

        const randomIndex = Math.floor(
            Math.random() * quests.length
        );

        currentQuest = quests[randomIndex];

        currentQuestCompleted = false;

        questText.innerHTML =
            `<strong>${currentQuest.title}</strong><br><br>
            ${currentQuest.text}`;

        questButton.textContent = "🎯 Завдання отримано!";

        if (completeButton) {

            completeButton.disabled = false;

        }

        if (sendQuestButton) {

            sendQuestButton.disabled = false;

        }

        if (cancelQuestButton) {

            cancelQuestButton.disabled = false;

        }

        saveProgress();

    });

}


if (sendQuestButton) {

    sendQuestButton.addEventListener("click", function() {

        if (!currentQuest) {
            return;
        }

        if (!tg || typeof tg.sendData !== "function") {
            alert("Відкрий Mini App через команду /app у Telegram, щоб надіслати квест боту.");
            return;
        }

        tg.sendData(JSON.stringify({
            type: "quest",
            title: currentQuest.title,
            text: currentQuest.text
        }));

    });

}


// ==========================================
// 11. ВИКОНАННЯ ЗАВДАННЯ
// ==========================================

function completeQuest() {

    if (currentQuest === null) {

        alert("Спочатку отримай своє завдання!");

        return;

    }

    if (currentQuestCompleted) {

        alert("Це завдання вже виконано!");

        return;

    }

    registerAction(
        "quest-timestamp",
        "inventory-timestamp",
        "level-timestamp"
    );

    currentQuestCompleted = true;
    completedQuestCount += 1;

    const profession = currentQuest.title;

    // Перевіряємо, чи є професія в наплічнику

    if (!inventory.includes(profession)) {

        inventory.push(profession);

        updateInventory();

        addXP(20);

        alert(
            "🎉 Завдання виконано!\n" +
            "Ти відкрив професію: " + profession +
            "\n\n⭐ +20 XP"
        );

    } else {

        alert(
            "🎉 Завдання виконано!\n" +
            "Ця професія вже є у твоїй колекції."
        );

    }

    if (completeButton) {

        completeButton.disabled = true;

    }

    if (tg && typeof tg.sendData === "function") {
        tg.sendData(JSON.stringify({
            type: "complete"
        }));
    }

    updateLevel();

    saveProgress();

}


// Нова кнопка «Виконано»

if (completeButton) {

    completeButton.addEventListener("click", completeQuest);

}

if (cancelQuestButton) {

    cancelQuestButton.addEventListener("click", function() {

        if (!currentQuest) {
            alert("Зараз немає завдання для скасування!");
            return;
        }

        currentQuest = null;
        currentQuestCompleted = false;
        questText.textContent =
            "Привіт! Завдання скасовано. Натисни кнопку, щоб отримати нове.";
        questButton.textContent = "✨ Нове завдання";
        sendQuestButton.disabled = true;
        completeButton.disabled = true;
        cancelQuestButton.disabled = true;
        saveProgress();

        if (tg && typeof tg.sendData === "function") {
            tg.sendData(JSON.stringify({
                type: "cancel"
            }));
        } else {
            alert("Відкрий Mini App через команду /app у Telegram, щоб скасувати завдання в чаті.");
        }

    });

}


if (progressPlayerButton) {

    progressPlayerButton.addEventListener("click", function() {

        updateLevel();

        const progress = getQuestProgress();
        let details =
            "Етап: " + progress.name +
            "\nВиконано завдань: " + completedQuestCount;

        if (progress.nextGoal > completedQuestCount) {
            details +=
                "\nДо наступного етапу: " +
                (progress.nextGoal - completedQuestCount) +
                " завдання";
        } else {
            details += "\nВищий етап досягнуто";
        }

        alert("📈 Твій прогрес\n\n" + details);

        if (tg && typeof tg.sendData === "function") {
            tg.sendData(JSON.stringify({
                type: "progress"
            }));
        }

    });

}


if (resetPlayerButton) {

    resetPlayerButton.addEventListener("click", function() {

        if (!confirm("Стерти весь прогрес у профілі та Mini App?")) {
            return;
        }

        inventory = [];
        currentInventory = [];
        totalXP = 0;
        completedQuestCount = 0;
        currentQuest = null;
        currentQuestCompleted = false;
        dailyRewardDateMemory = null;

        try {
            localStorage.removeItem("careerGameProgress");
            localStorage.removeItem("dailyRewardDate");
        } catch (error) {
            console.warn("Не вдалося очистити локальний прогрес:", error);
        }

        questText.textContent =
            "Привіт! Я твій провідник професій. Натисни кнопку, щоб отримати перше завдання!";
        questButton.textContent = "✨ Нове завдання";
        sendQuestButton.disabled = true;
        completeButton.disabled = true;
        cancelQuestButton.disabled = true;

        updateLevel();
        updateInventory();
        updateDailyReward();

        document.querySelectorAll(".timestamp")
            .forEach(function(timestamp) {
                timestamp.textContent = "Востаннє оновлено: ще не було";
            });

        if (tg && typeof tg.sendData === "function") {
            tg.sendData(JSON.stringify({
                type: "reset"
            }));
        } else {
            alert("Відкрий Mini App через команду /app у Telegram, щоб стерти дані бота.");
        }

    });

}




// ==========================================
// 12. НАПЛІЧНИК І ВІДПРАВКА В TELEGRAM
// ==========================================

if (inventoryButton && inventoryList) {

    inventoryButton.addEventListener("click", function() {

        registerAction("inventory-timestamp");

        const shuffledItems = [...inventoryItemsPool];

        shuffledItems.sort(() => Math.random() - 0.5);

        currentInventory = shuffledItems.slice(0, 3);

        inventoryList.innerHTML = "";

        currentInventory.forEach(function(item) {

            const li = document.createElement("li");

            li.textContent = item;

            inventoryList.appendChild(li);

        });

        // Показуємо підказку перед відправленням

        if (inventoryHint) {
            inventoryHint.hidden = false;
        }

        if (tg && tg.MainButton) {

            tg.MainButton.setText(
                "Надіслати спорядження в чат 🎒"
            );

            tg.MainButton.show();

        }

    });

}


// ==========================================
// 13. ВІДПРАВКА НАПЛІЧНИКА В БОТА
// ==========================================

if (tg && tg.MainButton) {

    tg.MainButton.onClick(function() {

        if (currentInventory.length === 0) {
            return;
        }

        if (typeof tg.sendData !== "function") {
            alert("Не вдалося надіслати спорядження. Відкрий Mini App через Telegram.");
            return;
        }

        const payload = {
            type: "inventory",
            items: currentInventory
        };

        tg.sendData(JSON.stringify(payload));

    });

}


// ==========================================
// 14. ЗАВАНТАЖЕННЯ ПІСЛЯ ПЕРЕЗАПУСКУ
// ==========================================

loadProgress();

updateLevel();

updateInventory();

updateDailyReward();

if (currentQuest && questText) {

    questText.innerHTML =
        `<strong>${currentQuest.title}</strong><br><br>
        ${currentQuest.text}`;

    if (questButton) {

        questButton.textContent = "🎯 Завдання отримано!";

    }

}

if (completeButton) {

    completeButton.disabled =
        currentQuest === null || currentQuestCompleted;

}

if (cancelQuestButton) {

    cancelQuestButton.disabled = currentQuest === null;

}

if (sendQuestButton) {

    sendQuestButton.disabled = currentQuest === null;

}


// ==========================================
// 15. РОЗУМНИЙ РОБОТ БОТИК
// ==========================================

const botikAvatar = document.getElementById("botik-avatar");

// Відкриття чату

if (botikAvatar && botikChat) {

    botikAvatar.addEventListener("click", function() {

        botikChat.classList.toggle("active");

    });

}

// Закриття чату

if (botikCloseChat && botikChat) {

    botikCloseChat.addEventListener("click", function() {

        botikChat.classList.remove("active");

    });

}


// ==========================================
// 16. НАСТРІЙ ПРОВІДНИКА
// ==========================================

const MOOD_PHRASES = [

    "Інструктор поруч! Розкажи, які справи сьогодні дали тобі енергію.",

    "Не обов'язково одразу знати, ким бути. Почнімо з того, що тобі цікаво.",

    "Якщо втомився — зроби паузу. Професійний вибір не потрібно вирішувати за один день.",

    "Чудово! Запам'ятай, яка діяльність викликала цей настрій — це корисна підказка про себе.",

    "Готовий досліджувати професії разом? Обери напрям, який хочеться спробувати."

];

const moodText = document.getElementById("mood-text");

const moodButton = document.getElementById("mood-button");


if (moodButton && moodText) {

    moodButton.addEventListener("click", function() {

        registerAction("mood-timestamp");

        const randomIndex = Math.floor(
            Math.random() * MOOD_PHRASES.length
        );

        moodText.textContent = MOOD_PHRASES[randomIndex];

    });

}
