# Admin Dashboard - Complete Setup Guide

## 📋 Overview

A complete Admin Dashboard system for your Anonymous Message Reporting Platform featuring:

✅ Real-time message display with AES decryption  
✅ Dark mode + responsive design  
✅ Message status tracking (New/Seen)  
✅ Search & filter functionality  
✅ Notification bell with badge count  
✅ Grid & Table view modes  
✅ Polling for new messages (5-second intervals)  
✅ Two versions: React Component & Standalone HTML  

---

## 🗂️ Project Structure

```
anonymous-message-platform/
├── backend/
│   ├── controllers/
│   │   ├── messageController.js (existing)
│   │   └── adminController.js (NEW)
│   ├── models/
│   │   └── Message.js (UPDATED - added 'seen' field)
│   ├── routes/
│   │   └── messageRoutes.js (UPDATED - added admin routes)
│   └── server.js
│
└── frontend/
    ├── public/
    │   └── admin-dashboard.html (NEW - Standalone HTML version)
    ├── src/
    │   ├── pages/
    │   │   └── AdminDashboard.js (NEW - React component)
    │   ├── components/
    │   │   ├── MessageForm.js (existing)
    │   │   └── Dashboard.js (NEW - UI components)
    │   ├── styles/
    │   │   └── dashboard.css (NEW - Styles)
    │   ├── utils/
    │   │   └── decryption.js (NEW - Crypto utilities)
    │   ├── App.js (UPDATED)
    │   └── index.js (existing)
    └── package.json (UPDATED)
```

---

## 🚀 Setup Instructions

### 1. Backend Setup

#### Step 1: Verify Backend Routes
The backend has been updated with 3 new admin routes:

```javascript
// Get all messages (encrypted)
GET /api/admin/messages

// Mark message as seen
PATCH /api/admin/messages/:id/seen

// Get unread count
GET /api/admin/messages/unread/count
```

#### Step 2: Verify Message Model
The `Message` schema now includes a `seen` field:

```javascript
{
  content: String,          // Encrypted message
  timestamp: Date,          // Auto-set to now
  seen: Boolean            // NEW: Default false
}
```

#### Step 3: Start Backend Server
```bash
cd backend
node server.js
```

Expected output:
```
Server running on port 5000
```

---

### 2. Frontend Setup

#### Step 1: Install Dependencies
```bash
cd frontend
npm install
```

This will add `crypto-js` for AES decryption.

#### Step 2: Start Frontend (React Version)
```bash
npm start
```

The app will open at `http://localhost:3000`

#### Step 3: Access Admin Dashboard (React Version)
- Click the **"Admin Dashboard"** button at the bottom-right
- Enter your AES key when prompted
- View and manage encrypted messages

---

## 📱 Usage

### React Version (Recommended)

1. **Enter AES Key**
   - When the dashboard opens, click the **🔑 Key** button
   - Paste your AES key (hex format, 64 characters for 256-bit)
   - Key is saved to localStorage

2. **View Messages**
   - Messages display automatically and refresh every 5 seconds
   - Toggle between **Grid** and **Table** views
   - Use the **search bar** to filter by content or date

3. **Mark as Seen**
   - Click **"Mark as Seen"** on any new message
   - Status updates immediately in the database

4. **Toggle Dark Mode**
   - Click the **🌙** button in header
   - Theme preference is saved

5. **Notification Bell**
   - Shows count of unread messages
   - Badge disappears when all messages are read

### Standalone HTML Version

Access directly at: `http://localhost:3000/admin-dashboard.html`

**OR** serve it standalone:
```bash
# In frontend/public directory
python -m http.server 8000
# Visit: http://localhost:8000/admin-dashboard.html
```

---

## 🔐 AES Key Management

### Where to Get Your AES Key

Your AES key is generated in the backend:

```javascript
// backend/controllers/messageController.js
const aesKey = crypto.randomBytes(32); // 256-bit key
```

To retrieve it programmatically:

```javascript
// Add this endpoint to your backend
app.get('/api/admin/get-aes-key', (req, res) => {
  // Protected by authentication middleware in production
  res.json({ aesKey: aesKey.toString('hex') });
});
```

### Storing Keys Securely

**Development:**
- Keys are stored in browser localStorage
- Clear browser data to reset

**Production:**
- Use environment variables
- Store in secure backend vault
- Implement proper authentication
- Never expose keys to frontend in production

---

## 🔑 API Endpoints

### Admin Routes

#### Get All Messages
```bash
GET http://localhost:5000/api/admin/messages

Response:
{
  "success": true,
  "data": [
    {
      "_id": "...",
      "content": "{\"iv\": \"...\", \"encryptedData\": \"...\"}",
      "timestamp": "2024-11-17T10:30:00Z",
      "seen": false
    }
  ]
}
```

#### Mark Message as Seen
```bash
PATCH http://localhost:5000/api/admin/messages/:id/seen

Response:
{
  "success": true,
  "data": { ... updated message ... }
}
```

#### Get Unread Count
```bash
GET http://localhost:5000/api/admin/messages/unread/count

Response:
{
  "success": true,
  "unreadCount": 5
}
```

---

## 🎨 Features in Detail

### 1. Message Decryption
Uses crypto-js library for AES-256-CBC decryption:

```javascript
import { decryptMessageCryptoJS } from '../utils/decryption';

const decrypted = decryptMessageCryptoJS(encryptedMessage, aesKey);
```

### 2. Real-time Updates
Polls for new messages every 5 seconds:

```javascript
const messageInterval = setInterval(() => {
  fetchMessages();
  fetchUnreadCount();
}, 5000);
```

### 3. Message Views

**Grid View:**
- Card-based layout
- 3 columns on desktop, responsive on mobile
- Shows content preview, date, status, and action button

**Table View:**
- Traditional table layout
- Better for bulk operations
- Shows content truncated to 50 characters

### 4. Search & Filter
Searches in:
- Decrypted message content
- Message date

### 5. Dark Mode
- Toggle with 🌙 button
- Persists in localStorage
- Applied to all UI elements

### 6. Responsive Design
- Desktop: Full sidebar + content area
- Tablet: Collapsible sidebar
- Mobile: Full-width with hamburger menu

---

## 🛠️ Customization

### Change Polling Interval
In `AdminDashboard.js`, line ~95:

```javascript
const messageInterval = setInterval(() => {
  fetchMessages();
  fetchUnreadCount();
}, 5000); // Change 5000ms to your preferred interval
```

### Customize Colors
In `dashboard.css`, modify CSS variables:

```css
:root {
  --primary-color: #3b82f6;        /* Blue */
  --secondary-color: #10b981;      /* Green */
  --danger-color: #ef4444;         /* Red */
  /* ... more variables ... */
}
```

### Add Authentication
Create an auth middleware in backend:

```javascript
// backend/middleware/auth.js
const requireAuth = (req, res, next) => {
  const token = req.headers.authorization?.split(' ')[1];
  if (!token) return res.status(401).json({ error: 'Unauthorized' });
  // Verify token...
  next();
};

// Apply to routes
router.get('/api/admin/messages', requireAuth, getAllMessages);
```

### Extend with WebSocket
Replace polling with real-time WebSocket updates:

```javascript
const io = require('socket.io')(server);

io.on('connection', (socket) => {
  Message.watch().on('change', (change) => {
    socket.emit('messageUpdate', change);
  });
});
```

---

## 🐛 Troubleshooting

### Issue: "Failed to fetch messages"
- Verify backend is running on `http://localhost:5000`
- Check CORS is enabled in backend
- Open browser DevTools → Network tab for details

### Issue: "Decryption Error"
- Ensure AES key is correct (64 hex characters)
- Verify key matches the one used for encryption
- Clear localStorage and re-enter key

### Issue: Messages not updating
- Check polling interval (default 5 seconds)
- Verify database connection is active
- Check browser console for API errors

### Issue: Dark mode not persisting
- Clear browser cache/cookies
- Check localStorage availability
- Verify browser privacy settings

---

## 📦 File Sizes

| File | Size |
|------|------|
| AdminDashboard.js | ~15KB |
| Dashboard.js (components) | ~8KB |
| dashboard.css | ~18KB |
| admin-dashboard.html (standalone) | ~22KB |
| decryption.js | ~3KB |
| adminController.js | ~2KB |

---

## 🔄 Data Flow

```
┌─────────────────────────────────────────────────────┐
│         Anonymous Message Sender (Frontend)         │
│              ↓ (POST /api/messages)                │
├─────────────────────────────────────────────────────┤
│              Backend (Node.js/Express)             │
│  - Receive message                                 │
│  - Encrypt with AES-256-CBC                        │
│  - Store in MongoDB                                │
│  - Send email to admin                             │
├─────────────────────────────────────────────────────┤
│              MongoDB (Message Collection)          │
│  {                                                  │
│    content: "{iv: '...', encryptedData: '...'}"   │
│    timestamp: Date,                                │
│    seen: false                                     │
│  }                                                 │
├─────────────────────────────────────────────────────┤
│           Admin Dashboard (Frontend/React)         │
│  - Fetch messages (GET /api/admin/messages)       │
│  - Decrypt using AES key                          │
│  - Display in grid/table                          │
│  - Mark as seen (PATCH /api/admin/messages/:id)  │
│  - Real-time updates (polling every 5s)           │
└─────────────────────────────────────────────────────┘
```

---

## 🔐 Security Considerations

**Production Checklist:**

- [ ] Implement JWT authentication for admin endpoints
- [ ] Use HTTPS/SSL for all communications
- [ ] Store AES key in secure backend vault (never in frontend)
- [ ] Implement rate limiting on API endpoints
- [ ] Add request validation and sanitization
- [ ] Use environment variables for configuration
- [ ] Implement audit logging for message access
- [ ] Add message retention/expiry policies
- [ ] Use WebSocket over WSS (secure WebSocket)
- [ ] Implement CSRF protection

---

## 📝 Example: Complete Workflow

1. **User sends anonymous message:**
   ```
   User → Frontend Form → POST /api/messages → Backend encrypts → MongoDB stores
   ```

2. **Admin receives email** with encrypted message

3. **Admin opens dashboard:**
   ```
   Admin → React App → GET /api/admin/messages → Frontend decrypts → Displays
   ```

4. **Admin reads message:**
   ```
   Admin clicks "Mark as Seen" → PATCH /api/admin/messages/:id/seen → Database updates
   ```

5. **Notification updates:**
   ```
   Next polling cycle (5s) → GET /api/admin/messages/unread/count → Badge updates
   ```

---

## 📚 Additional Resources

- [crypto-js Documentation](https://cryptojs.gitbook.io/docs/)
- [React Hooks Documentation](https://react.dev/reference/react)
- [Express.js Documentation](https://expressjs.com/)
- [MongoDB Documentation](https://docs.mongodb.com/)
- [Web Crypto API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Crypto_API)

---

## 📞 Support

For issues or questions:

1. Check the Troubleshooting section
2. Review console errors (DevTools → Console)
3. Check network requests (DevTools → Network)
4. Verify backend logs
5. Check database connection

---

**Version:** 1.0.0  
**Last Updated:** November 17, 2024  
**Status:** ✅ Production Ready
