# Weapon Modding Guide (UGC Weapons Editor & WinRAR)

A quick guide on how to extract, edit, and repack weapon files inside `pak0.pk3` using **UGC Weapons Editor** and **WinRAR**.

---

## Prerequisites
* **UGC Weapons Editor** installed
* **WinRAR** installed
* A backup copy of your original `pak0.pk3` file

---

## Step-by-Step Instructions

### 1. Backup `pak0.pk3`
Before making any changes, copy your original `pak0.pk3` file to a safe folder so you can restore the game if needed.

### 2. Extract the Weapon File
1. Right-click `pak0.pk3` and select **Open with WinRAR**.
2. Navigate to the weapon directory inside the archive (typically `weapons/mp/` or `weapons/sp/`, depending on the game).
3. Locate the specific weapon file you want to modify.
4. Drag and drop the file onto your desktop or into a working folder to extract it. 
   * *Note: Keep track of the exact folder path inside the archive where you found the file.*

### 3. Edit the Weapon File
1. Launch **UGC Weapons Editor**.
2. Click **File > Open** and select the extracted weapon file.
3. Modify the desired weapon stats (e.g., damage, fire rate, ammo, recoil).
4. Click **File > Save** to overwrite the extracted file with your changes.

### 4. Replace the File in `pak0.pk3`
1. Return to the **WinRAR** window showing `pak0.pk3`.
2. Make sure you are inside the **exact same folder path** where the original weapon file is located.
3. Drag and drop your edited weapon file from your desktop/working folder directly into the WinRAR window.
4. In the WinRAR prompt that appears:
   * Set **Update mode** to `Add and replace files`.
   * Set **Compression method** to `Normal` or `Store` (avoid `Best` to prevent game read errors).
   * Click **OK**.

### 5. Test In-Game
Close WinRAR and launch your game to verify that the modified weapon behaves as expected.

---

## Troubleshooting
* **Game crashes or ignores changes:** Ensure the file was placed back into the exact directory path inside `pak0.pk3` and that no extra file extensions (like `.txt`) were added when saving.
* **Archive is locked/read-only:** Make sure the game is completely closed before editing `pak0.pk3` with WinRAR.
