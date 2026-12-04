# devtool-py-redos-regex-auditor — Regex Explainer & Catastrophic Backtracking (ReDoS) Detector

> Inspects regular expressions using Python's sre_parse tree to explain tokens and detect nested quantifiers vulnerable to Regular Expression Denial of Service (ReDoS).

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-success.svg)](#)

## Overview | نظرة عامة
**EN:** Inspects regular expressions using Python's sre_parse tree to explain tokens and detect nested quantifiers vulnerable to Regular Expression Denial of Service (ReDoS).

**AR (محلل التعبيرات النمطية Regex وكاشف ثغرات ReDoS):** يفكك بنية التعبيرات النمطية ويكتشف التداخل الكمي الخطير المسبب لهجمات تعطيل الخدمة ReDoS.

## Quick Start | التشغيل السريع
```bash
git clone https://github.com/ElNeMeR70/devtool-py-redos-regex-auditor.git
cd devtool-py-redos-regex-auditor
python core.py "^(a+)+$"
```

## Run Unit Tests | تشغيل الاختبارات
```bash
python -m unittest discover -v
```

## Author
**Eng. Mahmoud Bek ElNemer** (`@ElNeMeR70`) — [ElNeMeR Mega Hub](https://elnemer-ai.com/megahub/tool.php?name=devtool-py-redos-regex-auditor)
