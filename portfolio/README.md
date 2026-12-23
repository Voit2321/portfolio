# Портфоліо Максима Топоровича

Навчальні проєкти студента першого курсу комп'ютерних наук, Європейський університет.

## Проєкти

| Проєкт | Що робить | Технології |
|---|---|---|
| [Лендінг «Перша чашка»](coffee-landing/) | Адаптивний сайт вигаданої кав'ярні | HTML, CSS |
| [Contrast Checker](contrast-checker/) | Перевіряє контраст тексту й фону за WCAG 2.2 | Python, unittest |

У папці кожного проєкту є власний README з описом та інструкцією із запуску.

## Запуск

**Портфоліо й лендінг:** завантажити репозиторій (Code → Download ZIP), розпакувати та відкрити `index.html` у браузері.

**Contrast Checker:** потрібен Python 3.8 або новіший.

```bash
cd contrast-checker
python contrast.py "#2b1d14" "#fff8ef"
python -m unittest
```

## Розгортання

Сайт працює на GitHub Pages: Settings → Pages → Deploy from a branch → `main`, `/ (root)`.

## Структура

```
index.html          сторінка портфоліо
portfolio.css       стилі портфоліо
preview.png         зображення лендінгу
coffee-landing/     проєкт 1
contrast-checker/   проєкт 2
```

## Авторство

Основу коду створено за допомогою ШІ-асистента Claude.
