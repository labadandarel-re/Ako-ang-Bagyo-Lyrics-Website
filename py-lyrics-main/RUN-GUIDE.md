Quick Run Guide
1. Open the project folder in VS Code.
2. Open Terminal → New Terminal.
3. Enter:
cd py-lyrics-main


4. Run the application:
python "ako ang bagyo - SHEAN.py"

http://localhost:8000

5. Wait for the lyrics application window to open.
STOP IS CTRL C

Note: If you're already inside the folder containing the .py file, skip Step 3.

Music: the song clip is "ako ang bagyo clip.wav" (keep it in this folder). If the lyrics feel late, raise music_offset at the top of the .py (try 0.3); if early, lower it (try -0.3).

Website: double-click start-website.bat (or run: python server.py). The page opens at http://localhost:8000. Type text, press G, and the lyrics window opens with your text in place of MANNY TAGAAN. Stop the server with Ctrl+C.