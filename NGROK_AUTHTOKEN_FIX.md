# ngrok Authtoken Setup - Full Path Version

## 🔧 Use Full Path for ngrok Commands

Since ngrok isn't in your PATH, use the complete path:

### Set Authtoken:
```cmd
C:\Users\Ralph\Downloads\ngrok-v3-stable-windows-amd64\ngrok.exe config add-authtoken 3AfIHCj7OTat2h6fCjk7P3MIxKq_pd5YYy8zyrUCx3SEa2U9
```

### Or Navigate to ngrok Folder First:
```cmd
cd C:\Users\Ralph\Downloads\ngrok-v3-stable-windows-amd64
.\ngrok.exe config add-authtoken 3AfIHCj7OTat2h6fCjk7P3MIxKq_pd5YYy8zyrUCx3SEa2U9
```

### Then Start ngrok:
```cmd
.\ngrok.exe http 5000
```

## 🚀 Quick Alternative: Local Network (No Setup Needed)

If you want to share immediately without ngrok setup:

1. **Find your IP:**
   ```cmd
   ipconfig
   ```

2. **Look for IPv4 Address** (like 192.168.1.x)

3. **Share this URL:** `http://[YOUR_IP]:5000`

4. **Make sure game is running:**
   ```cmd
   python app.py
   ```

## ✅ Test ngrok After Setup

After setting the authtoken, test with:
```cmd
.\ngrok.exe version
```

## 📱 Both Options Ready

- **ngrok:** Works from anywhere (internet)
- **Local Network:** Works on same WiFi (instant)

Choose whichever is easier for you!
