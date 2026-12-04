# Weekly Study Time Tracker

A menu-driven Python console application to log weekly study sessions into a CSV file, analyze study statistics using **NumPy** and **Pandas**, and visualize trends using **Matplotlib** and **Seaborn**.

---

## 1. Program Design & Plan (Phase 1)
- **Record Structure (`StudySession` class):**
  - `day` (`int`): Day of the week (`1` = Monday through `7` = Sunday).
  - `subject` (`str`): Name of the subject studied.
  - `minutes` (`int`): Positive whole number of minutes studied.
- **Program Flow:**
  - `main()` runs a `while True` menu loop with 5 options: Add a session, View saved sessions, Show a summary, Display charts, and Exit.
  - Separate functions (`add_session()`, `view_sessions()`, `show_summary()`, `display_charts()`) keep storage, analytics, and plotting modular.
  - `try-except` blocks catch invalid inputs (`ValueError`) and missing files (`FileNotFoundError`).

---

## 2. Setup & Run Instructions (Phase 5)
1. Install required Python libraries:
   ```bash
   pip install numpy pandas matplotlib seaborn
   ```
2. Ensure `study_tracker.py` and `study_log.csv` are in the same directory.
3. Run the application:
   ```bash
   python study_tracker.py
   ```
4. Select options `1` through `5` from the interactive console menu.

---

## 3. Sample Analytics Output (Phases 2 & 3)
Running **Option 3 (Show a summary)** on the 12 sample sessions in `study_log.csv` outputs:

```text
--- Study Time Summary (NumPy) ---
Total Study Time      : 665 minutes
Average per Session   : 55.42 minutes
Longest Single Session: 80 minutes

--- Total Minutes by Subject (Pandas) ---
Python         : 280 minutes
Mathematics    : 225 minutes
Electronics    : 160 minutes

--- Total Minutes by Day (Pandas, Day Order) ---
Day 1 (Mon)     : 105 minutes
Day 2 (Tue)     : 90 minutes
Day 3 (Wed)     : 135 minutes
Day 4 (Thu)     : 100 minutes
Day 5 (Fri)     : 115 minutes
Day 6 (Sat)     : 120 minutes
```

---

## 4. Test Results (Phase 5)

### Test 1: Valid Session Entry
- **Input:** Option `1` -> Day: `7`, Subject: `Python`, Minutes: `50`
- **Result:**
  ```text
  Session saved: Day 7 (Sun) | Python          | 50 mins
  ```

### Test 2: Invalid Minutes Entry
- **Input:** Option `1` -> Day: `2`, Subject: `Mathematics`, Minutes: `-15` (or `abc`)
- **Result:**
  ```text
  Input Error: Minutes studied must be a positive whole number greater than 0.
  ```
  *(Or `Input Error: invalid literal for int() with base 10: 'abc'` when non-numeric text is entered; no corrupt row is written to the CSV).*

### Test 3: Missing CSV File
- **Action:** Temporarily renamed/removed `study_log.csv` and selected Option `2` (or `3` / `4`).
- **Result:**
  ```text
  Missing File Error: 'study_log.csv' was not found. Add a session first.
  ```

---

## 5. Chart Observations (Phases 4 & 5)
1. **Subject Comparison (`subject_bar.png`):** **Python** received the highest total study time at **280 minutes** (about 42% of the week's 665 total minutes), followed by **Mathematics** (**225 minutes**) and **Electronics** (**160 minutes**).
2. **Daily Trend (`day_line.png`):** Study duration peaked mid-week on **Day 3 (Wednesday) at 135 minutes**, dipped slightly on Day 2 (90 minutes) and Day 4 (100 minutes), and rose steadily again toward the weekend across Day 5 (115 minutes) and Day 6 (120 minutes).