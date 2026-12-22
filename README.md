<div align="center">

<br />

# 🌱 English for Maysara

### _200 English verbs for level A1, with a progress tracker_

<br />

![HTML5](https://img.shields.io/badge/HTML5-Tracker-1B7F3B?style=flat-square&logo=html5&logoColor=white)
![Python](https://img.shields.io/badge/Python-PDF%20and%20HTML%20build-1B7F3B?style=flat-square&logo=python&logoColor=white)
![PDF](https://img.shields.io/badge/PDF-Print%20version-3B6FB6?style=flat-square)

<br />

> The 200 most useful A1 verbs in **Present Simple, Present Continuous and Past Simple**.
> Every verb has nine examples: a statement, a negative and a question in each tense,
> with a Russian translation.

<br />

</div>

---

## ✨ Features

- **✅ Interactive tracker** — tick off verbs and watch the progress wheel; it is saved in the browser
- **🖨️ Print version** — a PDF with checkboxes and a ring of 200 segments to colour in
- **🎨 Colour coding** — each tense, preposition and time phrase has its own colour
- **🔤 Easy to find** — verbs are sorted A–Z with letter dividers
- **🚫 State verbs marked** — 15 verbs such as *know*, *want* and *like* have a note instead of Continuous examples

---

## 🧰 Tools & Tech Stack

| Layer       | Tools                                 |
| ----------- | ------------------------------------- |
| **Tracker** | HTML, CSS and JavaScript              |
| **PDF**     | Python with `reportlab`, DejaVu fonts |
| **Storage** | Browser `localStorage`                |

---

## 📁 Project Structure

```
English-for-Maysara/
├── index.html                  # Interactive tracker
├── 200_verbs_tracker.html      # The same tracker as a separate file
├── 200_verbs_present_A1.pdf    # Version for printing
└── src/                        # Scripts that build both files
```

---

## 🚀 Getting Started

**1. Clone the repository**

```bash
git clone https://github.com/KausarShangareeva/English-for-Maysara.git
cd English-for-Maysara
```

**2. Open the tracker**

Open `index.html` in any browser, or print `200_verbs_present_A1.pdf`.

**3. Rebuild the files** (optional)

```bash
pip install reportlab
cd src
python3 build_pdf3.py   # PDF
python3 build_html.py   # HTML tracker
```

---

## 🎨 Colour Guide

| Part               | Colour    |
| ------------------ | --------- |
| Present Simple     | Green     |
| Present Continuous | Purple    |
| Past Simple        | Blue      |
| Prepositions       | Red       |
| Time               | Turquoise |
| Translation        | Grey      |

Marks: `+` statement, `–` negative, `?` question.

---

<div align="center">

<br />

Made with care for Maysara 🌱

</div>
