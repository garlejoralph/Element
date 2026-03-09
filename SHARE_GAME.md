# How to Share the Periodic Table Challenge Game

## 🌐 Option 1: Local Network Sharing (Easiest)

### Step 1: Find Your Local IP Address
1. **Open Command Prompt** (Windows) or Terminal (Mac/Linux)
2. **Run this command:**
   ```bash
   ipconfig
   ```
3. **Look for "IPv4 Address"** (usually starts with 192.168.x.x or 10.0.x.x)

### Step 2: Configure Flask for External Access
1. **Stop the current Flask server** (Ctrl+C in terminal)
2. **Modify the Flask app** to accept external connections:
   ```python
   app.run(debug=True, host='0.0.0.0', port=5000)
   ```
3. **Restart the server:**
   ```bash
   python app.py
   ```

### Step 3: Share with Your Friend
1. **Share your IP address** with your friend
2. **Friend accesses:** `http://[YOUR_IP]:5000`
3. **Example:** If your IP is 192.168.1.100, friend goes to `http://192.168.1.100:5000`

---

## 🌍 Option 2: Using ngrok (Recommended for Internet Sharing)

### Step 1: Install ngrok
1. **Download ngrok** from https://ngrok.com/download
2. **Extract and run** from command line

### Step 2: Run ngrok
1. **Start your Flask game:** `python app.py`
2. **Open new terminal** and run:
   ```bash
   ngrok http 5000
   ```
3. **Copy the HTTPS URL** ngrok provides (looks like: `https://random-string.ngrok.io`)

### Step 3: Share the ngrok URL
1. **Send the ngrok URL** to your friend
2. **Anyone can access** your game from anywhere on the internet

---

## 📱 Option 3: Create a Portable Version

### Step 1: Create a ZIP Package
1. **Create a zip file** of your game folder:
   ```bash
   # Right-click on the webgame folder → Send to → Compressed (zipped) folder
   ```

### Step 2: Share the ZIP File
1. **Send the ZIP file** via email, Discord, USB drive, etc.
2. **Friend extracts** and runs:
   - Unzip the file
   - Install Flask: `pip install Flask`
   - Run: `python app.py`

---

## 🔧 Option 4: Deploy to a Free Hosting Service

### Step 1: Prepare for Deployment
1. **Create requirements.txt** (already exists)
2. **Add a startup script** for web servers

### Step 2: Deploy Options
- **PythonAnywhere:** Free Python hosting
- **Replit:** Online code editor with sharing
- **Glitch:** Free web hosting
- **Vercel:** Deploy with simple configuration

---

## 🎮 Quick Sharing Instructions for Your Friend

### What Your Friend Needs:
1. **Python installed** on their computer
2. **Flask installed:** `pip install Flask`
3. **The game files** (you can send via ZIP)

### How to Run:
1. **Extract the ZIP file**
2. **Open terminal** in the webgame folder
3. **Install dependencies:** `pip install -r requirements.txt`
4. **Run the game:** `python app.py`
5. **Open browser:** Go to `http://localhost:5000`

---

## 📋 Troubleshooting

### Common Issues:
- **"Address already in use"** → Change port: `app.run(port=5001)`
- **"Flask not found"** → Install: `pip install Flask`
- **"Permission denied"** → Run as administrator
- **Firewall blocking** → Allow Python/Flask through firewall

### Network Tips:
- **Same WiFi network** works best for local sharing
- **ngrok** works for internet sharing
- **ZIP sharing** is most reliable for different computers

---

## 🚀 Recommended Method

**For quick testing with a friend on the same network:** Use **Option 1 (Local Network)**
**For sharing with anyone online:** Use **Option 2 (ngrok)**
**For long-term sharing:** Use **Option 3 (ZIP package)**

Choose the method that works best for your situation!
