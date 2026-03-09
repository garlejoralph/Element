# Fix "Site Can't Be Reached" Error

## 🚨 Why This Happens

**Local IP addresses (192.168.x.x) only work on the same network.**

When your friend uses cellular data, they're on a different network than your WiFi, so they can't reach your local IP.

## ✅ Solution 1: Friend Uses Same WiFi

**Easiest fix:** Your friend connects to the same WiFi network as you.

1. **Friend turns off cellular data**
2. **Friend connects to your WiFi**
3. **Friend accesses:** `http://[YOUR_IP]:5000`

## 🌐 Solution 2: Use ngrok (Internet Sharing)

**For sharing with anyone on any network:**

### Step 1: Set up ngrok authtoken
```cmd
cd C:\Users\Ralph\Downloads\ngrok-v3-stable-windows-amd64
.\ngrok.exe config add-authtoken 3AfIHCj7OTat2h6fCjk7P3MIxKq_pd5YYy8zyrUCx3SEa2U9
```

### Step 2: Start ngrok
```cmd
.\ngrok.exe http 5000
```

### Step 3: Share the ngrok URL
Copy the "Forwarding" URL like: `http://random-letters.ngrok.io`

## 📱 Solution 3: Check Firewall

If friend is on same WiFi and still can't connect:

### Check Windows Firewall:
1. **Search for "Windows Defender Firewall"**
2. **Click "Allow an app through firewall"**
3. **Find "Python"** or add it manually
4. **Check both "Private" and "Public" networks**

### Check Flask is running:
```cmd
netstat -an | findstr :5000
```
Should show something like: `0.0.0.0:5000`

## 🔍 Troubleshooting Steps

### Step 1: Test Locally
Open `http://localhost:5000` in your browser - does it work?

### Step 2: Test Your IP
Open `http://[YOUR_IP]:5000` in your browser - does it work?

### Step 3: Check Network
```cmd
ping [YOUR_IP]
```
From your friend's computer on same WiFi

## 🎯 Quick Test

1. **Make sure your game is running:**
   ```cmd
   python app.py
   ```

2. **Check it works locally:**
   - Open browser
   - Go to `http://localhost:5000`
   - Should show your game

3. **If local works, try ngrok for internet sharing**

## 📋 Network Type Guide

| Network Type | Sharing Method | Works For |
|--------------|----------------|-----------|
| Same WiFi | Local IP | Friends on your WiFi |
| Different Network | ngrok | Anyone, anywhere |
| Cellular Data | ngrok only | Internet users |

---

**Recommendation: Use ngrok for sharing with friends on cellular data!**
