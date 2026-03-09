# 🎮 How to Share Your Periodic Table Game

## 🏠 Option 1: Local Network Sharing (Same WiFi)

### Steps:
1. **Find your local IP address:**
   - Open Command Prompt
   - Run: `ipconfig`
   - Look for "IPv4 Address" (usually 192.168.x.x or 10.x.x.x)

2. **Start the game server:**
   ```bash
   cd c:\Users\Ralph\Desktop\webgame
   python app.py
   ```

3. **Share the link with friends:**
   - Your friends on the same WiFi can access: `http://YOUR_IP:5000`
   - Example: `http://192.168.1.100:5000`

### ✅ Pros:
- Free and instant
- No setup required
- Works for anyone on same WiFi

### ❌ Cons:
- Only works on same network
- Friends need to be at your location or on same WiFi

---

## 🌍 Option 2: Ngrok (Internet Sharing)

### Steps:
1. **Download Ngrok:** https://ngrok.com/download
2. **Extract to a folder** (e.g., `C:\ngrok`)
3. **Sign up for free account** at https://ngrok.com
4. **Get your authtoken** from dashboard
5. **Setup authtoken:**
   ```bash
   cd C:\ngrok
   ngrok config add-authtoken YOUR_AUTH_TOKEN
   ```

6. **Start your game:**
   ```bash
   cd c:\Users\Ralph\Desktop\webgame
   python app.py
   ```

7. **Start ngrok tunnel:**
   ```bash
   cd C:\ngrok
   ngrok http 5000
   ```

8. **Share the ngrok URL** (looks like: `https://random-words.ngrok.io`)

### ✅ Pros:
- Works over internet
- Friends can play from anywhere
- Professional sharing link

### ❌ Cons:
- Requires ngrok setup
- Free ngrok has time limits
- Need to keep both running

---

## 🚀 Option 3: PythonAnywhere (Free Hosting)

### Steps:
1. **Sign up** at https://www.pythonanywhere.com
2. **Create new Web App**
3. **Upload your files:**
   - `app.py`
   - `templates/` folder
   - `static/` folder
4. **Configure web app** to run `app.py`
5. **Get your permanent URL**

### ✅ Pros:
- Permanent hosting
- Professional URL
- Always available

### ❌ Cons:
- Setup time required
- Free tier has limitations

---

## 📱 Quick Sharing Commands

### Local Network:
```bash
# Find your IP
ipconfig

# Start game
cd c:\Users\Ralph\Desktop\webgame
python app.py

# Share: http://YOUR_IP:5000
```

### Ngrok:
```bash
# Start game
cd c:\Users\Ralph\Desktop\webgame
python app.py

# Start ngrok (in new terminal)
cd C:\ngrok
ngrok http 5000

# Share the ngrok URL shown
```

---

## 🔧 Troubleshooting

### "Site can't be reached" on local network:
- Make sure firewall allows Python
- Check if both devices are on same WiFi
- Verify IP address is correct

### Ngrok authentication issues:
- Verify authtoken is correct
- Make sure ngrok is in PATH or use full path
- Check internet connection

### Game not loading:
- Make sure `app.py` is running
- Check port 5000 isn't used by other apps
- Refresh the browser page

---

## 🎯 Recommended Method

**For quick testing:** Use Local Network Sharing
**For internet sharing:** Use Ngrok
**For permanent hosting:** Use PythonAnywhere

Choose the method that works best for your needs! 🚀
