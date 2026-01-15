# Antigravity Gemini Translation Notes / 說明

This repository documents the context and process of translating a reference project into a Gemini version using Google Antigravity. It is intentionally kept separate so that these notes do not appear in the translated project itself.

本專案用於記錄我使用 Google Antigravity 參考另一個專案後，轉譯成 Gemini 版本的過程與背景說明，避免將這些資訊混入轉譯後的專案中。

## Background / 背景

- I referenced `https://github.com/ChrisWiles/claude-code-showcase.git` via Google Antigravity and produced a corresponding Gemini version.
- The prompt I provided was:

```
Do you know this project?
https://github.com/ChrisWiles/claude-code-showcase.git
Clone it and create a corresponding Gemini version. Make sure to verify the project thoroughly and do not miss any files. You may only ignore the original .git directory; all other files (including dotfiles) must be included.
```

- This produced another project: [https://github.com/joeangel/gemini-showcase](https://github.com/joeangel/gemini-showcase), a Gemini Code configuration showcase that demonstrates skills/agents workflows like auto-repair, review, triage, refactor, and planning.

- 我透過 Google Antigravity 參考專案 `https://github.com/ChrisWiles/claude-code-showcase.git` 並轉譯出一版 Gemini 的版本。
- 我提供的 Prompt 如下：

```
你知道這個專案嗎？
https://github.com/ChrisWiles/claude-code-showcase.git
把它 clone 下來，並且做一個與之對應的 Gemini 版本。記得要檢查專案的嚴謹，不要缺檔案。只能忽略原專案的 .git，其他檔案（包涵 . 開頭的檔案）都要考量進去
```

- 因此生成了另一個專案：[https://github.com/joeangel/gemini-showcase](https://github.com/joeangel/gemini-showcase)，用於展示 Gemini Code 的設定與技能/代理人工作流程，例如自動修復、審查、分派、重構與規劃。

## Notes / 補充說明

- The two Python files in this repository were generated during the Google Antigravity process and are kept here for reference.
- I do not want these notes in the translated project, so this separate repository exists to store and explain them.

- 本專案資料夾內的兩個 Python 檔案為 Google Antigravity 過程中產生的，保留在此作為參考。
- 我不想把這些資訊放入轉譯後的專案內，所以另外建立此專案集中保存與說明。
