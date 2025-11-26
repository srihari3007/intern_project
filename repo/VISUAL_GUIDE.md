# Admin Dashboard - Visual Guide & Examples

## 🎯 Dashboard Layout

### Desktop View
```
┌─────────────────────────────────────────────────────────────────────────┐
│  ☰                                          🔔(5)   🌙   🔑 Key        │
│  Message Dashboard                                                      │
├──────────┬──────────────────────────────────────────────────────────────┤
│          │  📊 Stats                                                    │
│ 📊       │  ├─ Total: 15    ├─ Unread: 5    ├─ Read: 10              │
│ Dashboard│  └───────────────────────────────────────────────────────    │
│          │                                                              │
│ 💬       │  🔍 Search...  [Grid] [Table]                             │
│ Messages │  ┌──────────────────────────────────────────────────────┐  │
│          │  │  ┌─────────────────────────────────────────┐         │  │
│ ⚙️       │  │  │ Message Card 1                          │         │  │
│ Settings │  │  │ "Hello this is a test message..."     │         │  │
│          │  │  │ Nov 17, 2024 [NEW]                    │         │  │
│          │  │  │ Mark as Seen →                        │         │  │
│          │  │  └─────────────────────────────────────────┘         │  │
│          │  │  ┌─────────────────────────────────────────┐         │  │
│          │  │  │ Message Card 2                          │         │  │
│          │  │  │ "Another message here..."              │         │  │
│          │  │  │ Nov 17, 2024 [SEEN]                   │         │  │
│          │  │  └─────────────────────────────────────────┘         │  │
│          │  └──────────────────────────────────────────────────────┘  │
└──────────┴──────────────────────────────────────────────────────────────┘
```

### Mobile View
```
┌─────────────────────────────┐
│ ☰  Message Dashboard  🔔(5) │
├─────────────────────────────┤
│  📊 Stats                   │
│  Total: 15  Unread: 5       │
│  Read: 10                   │
│  🔍 Search...               │
│  [Grid] [Table]             │
│  ┌─────────────────────────┐│
│  │ Message Card 1          ││
│  │ "Hello this is a test.."││
│  │ Nov 17, 2024 [NEW]      ││
│  │ Mark as Seen →          ││
│  └─────────────────────────┘│
│  ┌─────────────────────────┐│
│  │ Message Card 2          ││
│  │ "Another message..."    ││
│  │ Nov 17, 2024 [SEEN]     ││
│  └─────────────────────────┘│
└─────────────────────────────┘
```

---

## 📊 Data Flow Diagram

### Message Flow
```
1. USER SENDS MESSAGE
   ┌──────────────────┐
   │  User's Browser  │
   │  (Message Form)  │
   └────────┬─────────┘
            │ POST /api/messages
            │ { content: "Hello" }
            ▼
   ┌──────────────────┐
   │  Backend Server  │
   │ - Validate input │
   │ - Encrypt AES    │
   │ - Save to DB     │
   │ - Send email     │
   └────────┬─────────┘
            │
            ▼
   ┌──────────────────┐
   │    MongoDB       │
   │ {                │
   │  content: "...", │
   │  seen: false     │
   │ }                │
   └──────────────────┘

2. ADMIN VIEWS MESSAGES
   ┌──────────────────┐
   │   Admin Browser  │
   │  (Dashboard)     │
   └────────┬─────────┘
            │ GET /api/admin/messages
            │ (polling every 5s)
            ▼
   ┌──────────────────┐
   │  Backend Server  │
   │ - Query DB       │
   │ - Return all     │
   └────────┬─────────┘
            │ [{...encrypted...}]
            ▼
   ┌──────────────────┐
   │   Dashboard      │
   │ - Decrypt AES    │
   │ - Display cards  │
   │ - Show stats     │
   └──────────────────┘

3. ADMIN MARKS AS SEEN
   ┌──────────────────┐
   │   Admin Browser  │
   │  Click "Mark"    │
   └────────┬─────────┘
            │ PATCH /api/admin/messages/:id/seen
            ▼
   ┌──────────────────┐
   │  Backend Server  │
   │ - Update DB      │
   │ - Set seen=true  │
   └────────┬─────────┘
            │ {success: true}
            ▼
   ┌──────────────────┐
   │   Dashboard      │
   │ - Update UI      │
   │ - Refresh count  │
   └──────────────────┘
```

---

## 🔐 Encryption/Decryption Flow

### Sending Message (Backend)
```javascript
const message = "Hello Admin";
const aesKey = crypto.randomBytes(32);  // 256-bit key
const iv = crypto.randomBytes(16);      // Initialization vector

// AES-256-CBC Encryption
const cipher = crypto.createCipheriv('aes-256-cbc', aesKey, iv);
let encrypted = cipher.update(message);
encrypted = Buffer.concat([encrypted, cipher.final()]);

// Storage Format
const stored = {
  iv: iv.toString('hex'),
  encryptedData: encrypted.toString('hex'),
  encryptedKey: rsa.encrypt(aesKey)  // RSA encrypted
};

// Save to MongoDB
await Message.create({ 
  content: JSON.stringify(stored),
  seen: false 
});
```

### Viewing Message (Dashboard)
```javascript
// 1. Fetch from API
const response = await fetch('/api/admin/messages');
const messages = response.data;

// 2. Get AES key from localStorage
const aesKeyHex = localStorage.getItem('aesKey');

// 3. Decrypt each message
const decrypted = messages.map(msg => {
  const parsed = JSON.parse(msg.content);
  
  // Use crypto-js
  const decryptedText = CryptoJS.AES.decrypt(
    CryptoJS.enc.Hex.parse(parsed.encryptedData),
    CryptoJS.enc.Hex.parse(aesKeyHex),
    {
      iv: CryptoJS.enc.Hex.parse(parsed.iv),
      mode: CryptoJS.mode.CBC,
      padding: CryptoJS.pad.Pkcs7
    }
  ).toString(CryptoJS.enc.Utf8);
  
  return decryptedText;
});

// 4. Display to admin
```

---

## 🎨 UI Component Examples

### Message Card (Grid View)
```
┌─────────────────────────────────┐
│ Message Card (Grid View)        │
├─────────────────────────────────┤
│                                 │
│ "This is an important message   │
│ that the user sent through the  │
│ anonymous form..."              │
│                                 │
│ Nov 17, 2024    [NEW]          │
│                                 │
│ Mark as Seen →                 │
└─────────────────────────────────┘
```

### Message Row (Table View)
```
┌──────────────────────┬───────────────────┬──────┬────────────┐
│ Message              │ Date              │ Status│ Action    │
├──────────────────────┼───────────────────┼──────┼────────────┤
│ "This is important.."│ Nov 17, 2024 10:30│ NEW  │ Mark Seen  │
│ "Another message"    │ Nov 17, 2024 09:15│ SEEN │            │
│ "Test message here"  │ Nov 16, 2024 14:22│ NEW  │ Mark Seen  │
└──────────────────────┴───────────────────┴──────┴────────────┘
```

### Notification Bell
```
    🔔
    └─ Badge: 5 (unread messages)
    
When clicked:
- Shows list of unread messages
- "Clear all" button
- Links to dashboard
```

### Status Badges
```
[NEW]  ← Blue badge, indicates unread
[SEEN] ← Gray badge, indicates read
```

### Search Bar
```
┌─────────────────────────────────────────┐
│ 🔍 Search messages...                   │
└─────────────────────────────────────────┘
     ↓
  Searches in:
  • Message content (decrypted)
  • Message date
  
  Results update in real-time
```

---

## 🔑 AES Key Modal

```
╔═════════════════════════════════╗
║ Enter AES Key                   ║
╠═════════════════════════════════╣
║                                 ║
║ Enter your AES key (hex format) ║
║ to decrypt messages:            ║
║                                 ║
║ ┌─────────────────────────────┐ ║
║ │ 3b82f633b82f633b82f633b82f6 │ ║
║ │ 33b82f633b82f633b82f633b82f6 │ ║
║ │ 33b82f633b82f633b82f633b82f6 │ ║
║ │ 33b82f633b82f63...          │ ║
║ └─────────────────────────────┘ ║
║                                 ║
║ [Cancel] [Save Key]             ║
║                                 ║
╚═════════════════════════════════╝
```

---

## 🌙 Dark Mode Toggle

### Light Mode
```
┌─────────────────────────────┐
│ Header        🔔  🌙  🔑 Key│
│ Background: White           │
│ Text: Dark Gray             │
│ Cards: White with gray text │
└─────────────────────────────┘
```

### Dark Mode
```
┌─────────────────────────────┐
│ Header        🔔  ☀️  🔑 Key│
│ Background: Dark Gray       │
│ Text: Light Gray            │
│ Cards: Dark with light text │
└─────────────────────────────┘
```

---

## 📱 Responsive Breakpoints

```
Mobile (< 480px)
├─ Hamburger menu (☰)
├─ Full-width content
├─ Stacked stats
├─ Single-column grid
└─ Touch-friendly buttons

Tablet (480px - 1024px)
├─ Sidebar can collapse
├─ 2-column grid
├─ Touch-optimized
└─ Readable typography

Desktop (> 1024px)
├─ Always-visible sidebar
├─ 3-column grid
├─ Hover effects
└─ Full feature set
```

---

## 🔄 Real-time Update Flow

```
Initial Load
    ↓
Dashboard fetches messages (GET)
    ↓
Display encrypted messages
    ↓
Admin enters AES key
    ↓
Dashboard decrypts messages
    ↓
Display decrypted messages
    ↓
Wait 5 seconds
    ↓
Fetch unread count (GET)
    ↓
Update badge
    ↓
Wait 5 seconds
    ↓
Fetch all messages (GET)
    ↓
Check for new/updates
    ↓
Update display
    ↓
Loop back to "Wait 5 seconds"

When admin clicks "Mark as Seen":
    ↓
Send PATCH request to backend
    ↓
Backend updates database
    ↓
Return success
    ↓
Update local state
    ↓
Refresh display
```

---

## 🎯 API Request/Response Examples

### GET /api/admin/messages

**Request:**
```
GET http://localhost:5000/api/admin/messages
```

**Response:**
```json
{
  "success": true,
  "data": [
    {
      "_id": "507f1f77bcf86cd799439011",
      "content": "{\"iv\": \"abc123...\", \"encryptedData\": \"def456...\"}",
      "timestamp": "2024-11-17T10:30:00.000Z",
      "seen": false
    },
    {
      "_id": "507f1f77bcf86cd799439012",
      "content": "{\"iv\": \"xyz789...\", \"encryptedData\": \"uvw012...\"}",
      "timestamp": "2024-11-17T09:15:00.000Z",
      "seen": true
    }
  ]
}
```

### PATCH /api/admin/messages/:id/seen

**Request:**
```
PATCH http://localhost:5000/api/admin/messages/507f1f77bcf86cd799439011/seen
```

**Response:**
```json
{
  "success": true,
  "data": {
    "_id": "507f1f77bcf86cd799439011",
    "content": "{\"iv\": \"...\", \"encryptedData\": \"...\"}",
    "timestamp": "2024-11-17T10:30:00.000Z",
    "seen": true
  }
}
```

### GET /api/admin/messages/unread/count

**Request:**
```
GET http://localhost:5000/api/admin/messages/unread/count
```

**Response:**
```json
{
  "success": true,
  "unreadCount": 5
}
```

---

## 🎓 Code Examples

### Decrypt a Message
```javascript
import { decryptMessageCryptoJS } from './utils/decryption';

const encryptedMessage = {
  iv: "abc123...",
  encryptedData: "def456..."
};

const aesKey = "3b82f633b82f633b82f633b82f633b82f633b82f633b82f633b82f633b82f633"; // 64 chars

const decrypted = decryptMessageCryptoJS(
  JSON.stringify(encryptedMessage),
  aesKey
);

console.log(decrypted); // "Hello Admin!"
```

### Fetch and Display Messages
```javascript
async function loadMessages() {
  try {
    const response = await fetch('http://localhost:5000/api/admin/messages');
    const data = await response.json();
    
    if (data.success) {
      const messages = data.data;
      
      messages.forEach(msg => {
        const decrypted = decryptMessageCryptoJS(msg.content, aesKey);
        
        // Create UI element
        const card = document.createElement('div');
        card.className = 'message-card';
        card.innerHTML = `
          <p>${decrypted}</p>
          <small>${new Date(msg.timestamp).toLocaleString()}</small>
          <span class="badge ${msg.seen ? 'seen' : 'new'}">
            ${msg.seen ? 'Seen' : 'New'}
          </span>
        `;
        
        document.getElementById('messages').appendChild(card);
      });
    }
  } catch (error) {
    console.error('Error:', error);
  }
}

loadMessages();
```

### Mark Message as Seen
```javascript
async function markAsSeen(messageId) {
  try {
    const response = await fetch(
      `http://localhost:5000/api/admin/messages/${messageId}/seen`,
      { method: 'PATCH' }
    );
    
    const data = await response.json();
    
    if (data.success) {
      console.log('Message marked as seen');
      loadMessages(); // Refresh
    }
  } catch (error) {
    console.error('Error:', error);
  }
}

// Usage
markAsSeen('507f1f77bcf86cd799439011');
```

---

## 🛠️ Configuration Examples

### Change Polling Interval (3 seconds instead of 5)
```javascript
// In AdminDashboard.js
const messageInterval = setInterval(() => {
  fetchMessages();
  fetchUnreadCount();
}, 3000); // ← Changed from 5000
```

### Change API Base URL
```javascript
// In AdminDashboard.js
const API_BASE = 'https://api.yourdomain.com/api';
```

### Customize Colors
```css
/* In dashboard.css */
:root {
  --primary-color: #ef4444;      /* Changed to red */
  --secondary-color: #f59e0b;    /* Changed to orange */
  --danger-color: #06b6d4;       /* Changed to cyan */
}
```

### Customize Admin Name
```javascript
<Sidebar 
  adminName="John Doe - Support Team" 
/>
```

---

## 🧪 Testing Examples

### Manual API Testing with curl

```bash
# Get all messages
curl http://localhost:5000/api/admin/messages

# Get unread count
curl http://localhost:5000/api/admin/messages/unread/count

# Mark message as seen (replace ID)
curl -X PATCH http://localhost:5000/api/admin/messages/[MESSAGE_ID]/seen
```

### Testing in Browser Console

```javascript
// Test API connection
fetch('http://localhost:5000/api/admin/messages')
  .then(r => r.json())
  .then(d => console.table(d.data))

// Check stored key
console.log(localStorage.getItem('aesKey'))

// Clear all local data
localStorage.clear()

// Test decryption
import { decryptMessageCryptoJS } from './utils/decryption'
const test = decryptMessageCryptoJS(testData, testKey)
```

---

## 📊 Statistics Example

```
┌─────────────────────────────────┐
│ Dashboard Statistics            │
├─────────────────────────────────┤
│ Total Messages      │     15    │
│ Unread Messages     │      5    │
│ Read Messages       │     10    │
│ Avg Response Time   │   120ms   │
│ Uptime              │  99.9%    │
└─────────────────────────────────┘
```

---

## 🔔 Notification Examples

### Success Alert
```
✓ Message marked as seen
```

### Error Alert
```
✗ Failed to fetch messages
```

### Info Alert
```
ℹ AES key saved successfully
```

### Warning Alert
```
⚠ Connection unstable
```

---

This visual guide should help you understand the complete flow, UI layout, and functionality of the Admin Dashboard!
