# Fix ngrok Not Found Error

## 🚨 The Problem
ngrok is not in your system's PATH, so Windows can't find it.

## ✅ Solution 1: Use Full Path

Instead of just `ngrok`, use the complete path:

```cmd
C:\Users\Ralph\Downloads\ngrok-v3-stable-windows-amd64\ngrok.exe http 5000
```

## ✅ Solution 2: Add to PATH (Permanent)

### Step 1: Copy ngrok to System Folder
1. **Copy ngrok.exe** from `C:\Users\Ralph\Downloads\ngrok-v3-stable-windows-amd64\`
2. **Paste into:** `C:\Windows\System32\`

### Step 2: Add to System PATH
1. **Search for "Environment Variables"** in Windows Start Menu
2. **Click "Edit the system environment variables"**
3. **Find "Path"** and click "Edit"
4. **Add to end:** `;C:\Windows\System32\`
5. **Click OK** on all windows

### Step 3: Restart Command Prompt
Close and reopen Command Prompt to apply changes

## ✅ Solution 3: Use from Current Folder

Navigate to ngrok folder first:

```cmd
cd C:\Users\Ralph\Downloads\ngrok-v3-stable-windows-amd64
.\ngrok.exe http 5000
```

## 🎯 Quick Test

After fixing, test with:
```cmd
ngrok version
```

If it shows version, it's working!

## 🚀 Now Try Again

```cmd
ngrok http 5000
```

This should work perfectly now!
