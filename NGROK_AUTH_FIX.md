# ngrok Authentication Setup

## 🚨 ngrok Now Requires Account Verification

ngrok has changed and now requires a free account and authtoken.

## 📋 Quick Setup Steps

### Step 1: Sign Up for ngrok Account
1. **Go to:** https://dashboard.ngrok.com/signup
2. **Create a free account** (takes 30 seconds)
3. **Check your email** for verification

### Step 2: Get Your Authtoken
1. **After signing up, go to:** https://dashboard.ngrok.com/get-started/your-authtoken
2. **Copy your authtoken** (looks like: `2abcdef1234...`)

### Step 3: Install Authtoken
1. **In Command Prompt, run:**
   ```cmd
   ngrok config add-authtoken YOUR_TOKEN_HERE
   ```
   (Replace YOUR_TOKEN_HERE with your actual token)

### Step 4: Start ngrok Again
```cmd
ngrok http 5000
```

## 🚀 Alternative: Use Local Network Instead

If you don't want to sign up for ngrok, use local network sharing:

### Find Your IP Address:
```cmd
ipconfig
```

### Look for "IPv4 Address" (like 192.168.1.x)

### Share with Your Friend:
- **Friend accesses:** `http://[YOUR_IP]:5000`
- **Works for same WiFi network**
- **No account needed**

## 📱 Local Network vs ngrok

| Method | Works For | Setup Time | Account Required |
|--------|-----------|-------------|------------------|
| Local Network | Same WiFi | 1 minute | No |
| ngrok | Anywhere | 2 minutes | Yes |

## 🎯 Recommendation

**For quick testing:** Use **Local Network** (same WiFi)
**For internet sharing:** Set up **ngrok account** (free)

---

## ⚡ Local Network Instructions (No Account Needed)

1. **Find your IP:**
   ```cmd
   ipconfig
   ```

2. **Look for IPv4 Address** (e.g., 192.168.1.100)

3. **Friend goes to:** `http://192.168.1.100:5000`

4. **Make sure your game is running:**
   ```cmd
   python app.py
   ```

**This works immediately without any account setup!**
