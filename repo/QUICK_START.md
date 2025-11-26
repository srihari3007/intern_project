# 🚀 Quick Start Guide - Admin Dashboard

## ⚡ 5-Minute Setup

### Step 1: Install Frontend Dependencies
```bash
cd frontend
npm install
```

### Step 2: Start Backend
```bash
cd backend
node server.js
```
✅ Backend running at `http://localhost:5000`

### Step 3: Start Frontend
```bash
cd frontend
npm start
```
✅ Frontend running at `http://localhost:3000`

### Step 4: Access Dashboard
- Click **"Admin Dashboard"** button (bottom-right)
- Paste your **AES Key** (hex format)
- View encrypted messages!

---

## 📋 What Was Added

### Backend Changes
1. **`backend/models/Message.js`**
   - Added `seen: Boolean` field to track read status

2. **`backend/controllers/adminController.js`** (NEW)
   - `getAllMessages()` - Fetch all messages
   - `markMessageAsSeen()` - Update message status
   - `getNewMessagesCount()` - Get unread count

3. **`backend/routes/messageRoutes.js`**
   - `GET /api/admin/messages`
   - `PATCH /api/admin/messages/:id/seen`
   - `GET /api/admin/messages/unread/count`

### Frontend Changes
1. **`frontend/src/pages/AdminDashboard.js`** (NEW)
   - Main dashboard component with all features

2. **`frontend/src/components/Dashboard.js`** (NEW)
   - UI components: NotificationBell, SearchBar, StatusBadge, Sidebar, MessageCard, AlertBox

3. **`frontend/src/styles/dashboard.css`** (NEW)
   - Complete styling with dark mode support

4. **`frontend/src/utils/decryption.js`** (NEW)
   - AES decryption utilities
   - Text formatting helpers

5. **`frontend/public/admin-dashboard.html`** (NEW)
   - Standalone HTML version (no React needed)

6. **`frontend/src/App.js`**
   - Updated to include dashboard toggle

---

## 🎯 Core Features

✅ **Real-time Message Display**
- Auto-refresh every 5 seconds
- Shows total, unread, and read message counts

✅ **AES Decryption**
- Decrypt messages on dashboard
- Support for crypto-js or Web Crypto API

✅ **Message Status Tracking**
- Mark messages as "New" or "Seen"
- Unread badge on notification bell

✅ **Search & Filter**
- Search by content or date
- Real-time filtering

✅ **View Modes**
- Grid view (cards)
- Table view (traditional)

✅ **Dark Mode**
- Toggle with 🌙 button
- Saved to localStorage

✅ **Responsive Design**
- Desktop with sidebar
- Mobile with hamburger menu

---

## 🔧 Configuration

### Backend Port
Edit `backend/server.js`:
```javascript
const PORT = process.env.PORT || 5000;
```

### Frontend API URL
Edit `frontend/src/pages/AdminDashboard.js`:
```javascript
const API_BASE = 'http://localhost:5000/api';
```

### Polling Interval
Edit `frontend/src/pages/AdminDashboard.js`:
```javascript
setInterval(() => {
  fetchMessages();
  fetchUnreadCount();
}, 5000); // 5 seconds
```

---

## 📦 Project Structure Overview

```
anonymous-message-platform/
├── backend/
│   ├── controllers/
│   │   ├── messageController.js
│   │   └── adminController.js (NEW)
│   ├── models/
│   │   └── Message.js (UPDATED)
│   ├── routes/
│   │   └── messageRoutes.js (UPDATED)
│   └── server.js
│
└── frontend/
    ├── public/
    │   └── admin-dashboard.html (NEW)
    ├── src/
    │   ├── pages/
    │   │   └── AdminDashboard.js (NEW)
    │   ├── components/
    │   │   └── Dashboard.js (NEW)
    │   ├── styles/
    │   │   └── dashboard.css (NEW)
    │   ├── utils/
    │   │   └── decryption.js (NEW)
    │   └── App.js (UPDATED)
    └── package.json (UPDATED)
```

---

## 🔑 How to Get Your AES Key

Your AES key is generated when backend starts:

```javascript
// backend/controllers/messageController.js (line 7)
const aesKey = crypto.randomBytes(32); // 256-bit key in hex
```

**Option 1: From Code**
```javascript
console.log(aesKey.toString('hex')); // Copy this
```

**Option 2: Add Debug Endpoint (Temporary)**
```javascript
app.get('/api/debug/aes-key', (req, res) => {
  res.json({ aesKey: aesKey.toString('hex') });
});
```

Then visit: `http://localhost:5000/api/debug/aes-key`

---

## 🎨 UI Components

### NotificationBell
Shows count of unread messages
```jsx
<NotificationBell count={unreadCount} onClick={handleClick} />
```

### SearchBar
Filter messages in real-time
```jsx
<SearchBar 
  value={searchTerm} 
  onChange={handleSearch}
  placeholder="Search messages..."
/>
```

### StatusBadge
Shows message status (New/Seen)
```jsx
<StatusBadge seen={message.seen} />
```

### MessageCard
Displays message in grid view
```jsx
<MessageCard 
  message={message}
  decrypted={decryptedText}
  seen={message.seen}
  onMarkSeen={handleMarkSeen}
/>
```

### Sidebar
Navigation sidebar
```jsx
<Sidebar 
  isOpen={sidebarOpen}
  toggleSidebar={toggleSidebar}
  adminName="Admin"
/>
```

---

## 🔄 API Usage Examples

### Fetch All Messages
```javascript
fetch('http://localhost:5000/api/admin/messages')
  .then(r => r.json())
  .then(data => console.log(data.data))
```

### Mark Message as Seen
```javascript
fetch('http://localhost:5000/api/admin/messages/[MESSAGE_ID]/seen', {
  method: 'PATCH'
})
  .then(r => r.json())
  .then(data => console.log(data.success))
```

### Get Unread Count
```javascript
fetch('http://localhost:5000/api/admin/messages/unread/count')
  .then(r => r.json())
  .then(data => console.log(data.unreadCount))
```

---

## 🌐 Standalone HTML Version

Access without React:

**Option 1: Via React App**
```
http://localhost:3000/admin-dashboard.html
```

**Option 2: Direct Serve**
```bash
cd frontend/public
python -m http.server 8000
# Visit: http://localhost:8000/admin-dashboard.html
```

**Option 3: Copy to Web Server**
```bash
cp frontend/public/admin-dashboard.html /var/www/html/
```

---

## 🆘 Common Issues

### "Failed to fetch messages"
- Verify backend is running
- Check CORS is enabled
- Verify API URL is correct

### "Decryption Error"
- Ensure AES key is correct format (hex)
- Key should be 64 characters (256-bit)
- Check key matches encryption key

### Notifications not updating
- Check browser console for errors
- Verify polling interval (default 5s)
- Check network tab for failed requests

### Dark mode not persisting
- Clear browser localStorage
- Try incognito/private window
- Check browser's private data settings

---

## 📱 Browser Support

✅ Chrome 90+  
✅ Firefox 88+  
✅ Safari 14+  
✅ Edge 90+  

---

## 🎓 Learning Resources

- Dashboard component: `frontend/src/pages/AdminDashboard.js`
- UI components: `frontend/src/components/Dashboard.js`
- Decryption utils: `frontend/src/utils/decryption.js`
- API controller: `backend/controllers/adminController.js`
- CSS styles: `frontend/src/styles/dashboard.css`

---

## ✅ Checklist

- [ ] Backend dependencies installed (`npm install` in backend)
- [ ] Frontend dependencies installed (`npm install` in frontend, added crypto-js)
- [ ] Backend running on port 5000
- [ ] Frontend running on port 3000
- [ ] AES key obtained from backend
- [ ] Can access dashboard at `/admin-dashboard` route
- [ ] Can view encrypted messages
- [ ] Can mark messages as seen
- [ ] Dark mode works
- [ ] Search filtering works

---

## 📝 Next Steps

1. **Security**: Implement JWT authentication for admin endpoints
2. **WebSocket**: Replace polling with real-time updates
3. **Analytics**: Add message statistics and charts
4. **Backup**: Implement message export/archive feature
5. **Notifications**: Add desktop/browser push notifications

---

**For detailed documentation, see:** `ADMIN_DASHBOARD_README.md`
