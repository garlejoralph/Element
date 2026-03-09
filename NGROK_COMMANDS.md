# Quick ngrok Commands for Sharing Your Game

## 🚀 Step 1: Download and Setup ngrok

If you haven't already downloaded ngrok:
1. Go to https://ngrok.com/download
2. Download the Windows version (ngrok-v3-stable-windows-amd64.zip)
3. Extract to a folder (like C:\ngrok\)

## 🎮 Step 2: Start Your Game

1. **Open Command Prompt** as Administrator
2. **Navigate to your game folder:**
   ```cmd
   cd C:\Users\Ralph\Desktop\webgame
   ```
3. **Start the Flask game:**
   ```cmd
   python app.py
   ```
   (Keep this window open)

## 🌐 Step 3: Start ngrok

1. **Open NEW Command Prompt** as Administrator
2. **Navigate to ngrok folder:**
   ```cmd
   cd C:\ngrok
   ```
3. **Start ngrok tunnel:**
   ```cmd
   ngrok http 5000
   ```

## 📋 Step 4: Share the URL

After running ngrok, you'll see output like this:
```
ngrok by @inconshreveable

Session Status                online
Account                       Your Name (Plan: Free)
Version                       3.9.0
Region                        United States (us-cal-1)
Latency                       -
Web Interface                 http://127.0.0.1:4040

Forwarding                    http://random-string.ngrok.io -> http://localhost:5000

Connections                   ttl     opn     rt1     rt5     p50     p90
                              0       0       0.00     0.00     0.00
```

## 🎯 The URL to Share

**Copy the "Forwarding" URL** - it looks like:
`http://abcdef1234.ngrok.io`

**This is the URL you send to your friend!**

## 📱 What Your Friend Does

1. **Paste the ngrok URL** in their browser
2. **The game loads** exactly like yours
3. **They can play** all 30 questions and see results

## 🔧 Alternative: One-Command Method

If you want to run both game and ngrok together:

1. **Create a batch file** (start-game.bat):
   ```batch
   @echo off
   echo Starting Periodic Table Game...
   start "Flask Game" cmd /k "cd /d C:\Users\Ralph\Desktop\webgame && python app.py"
   echo Starting ngrok tunnel...
   start "ngrok" cmd /k "cd /d C:\ngrok && ngrok http 5000"
   pause
   ```

2. **Double-click start-game.bat** - it opens both windows

## 🎮 Testing the Connection

1. **Test it yourself:** Paste the ngrok URL in your browser
2. **Check both services:** Make sure game and ngrok are both running
3. **Share the URL:** Send the ngrok URL to your friend

## ⚡ Pro Tips

- **Keep both windows open** while sharing
- **Use the free version** - it's perfect for testing
- **The URL changes** each time you restart ngrok
- **Bookmark the ngrok URL** for easy access

## 🚨 Troubleshooting

**"ngrok is not recognized"** → Add ngrok to PATH or use full path:
```cmd
C:\ngrok\ngrok.exe http 5000
```

**"Port 5000 already in use"** → Change Flask port:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```
Then use: `ngrok http 5001`

---

**Ready to share! Your friend can now play your Periodic Table Challenge from anywhere! 🎉**
