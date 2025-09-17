# Electronic Waste Management System

A comprehensive e-waste management system built with Python Flask backend and modern responsive frontend. This application helps users manage electronic waste responsibly by tracking items, scheduling collections, and monitoring environmental impact.

## Features

### Core Features
- **User Authentication**: Secure registration and login system with JWT tokens
- **E-Waste Item Management**: Add, view, edit, and delete electronic waste items
- **Collection Scheduling**: Schedule pickups for e-waste items with date/time selection
- **Dashboard Analytics**: View statistics and environmental impact
- **Profile Management**: Edit user profile and change passwords

### New Advanced Features
- **🤖 AI Waste Scanner**: Upload photos to get AI-powered waste classification and disposal recommendations
- **🌱 Carbon Footprint Calculator**: Track environmental impact with CO₂, energy, and water savings
- **👥 Community Feed**: Share eco-hacks, DIY crafts, cleanup stories with photos and comments
- **📊 Data Analytics Dashboard**: Comprehensive stats, trends, and community leaderboards
- **📝 Complaint/Feedback System**: Report issues like missed pickups or overflowing bins

### Technical Features
- **Progressive Web App (PWA)**: Install as a native app on mobile devices
- **Mobile-First Design**: Optimized for smartphones, tablets, and desktops
- **Touch-Friendly Interface**: Gesture support and haptic feedback
- **Offline Functionality**: Service worker for caching and offline access
- **Responsive Design**: Adaptive layouts for all screen sizes on desktop and mobile
- **File Upload Support**: Image handling for scanner, community posts, and complaints

## 🏗️ Project Structure

```
e-waste/
├── backend/                    # Flask backend application
│   ├── app/
│   │   ├── __init__.py        # Flask app factory
│   │   ├── config.py          # Configuration settings
│   │   ├── models/            # Database models
│   │   │   ├── user.py        # User model with authentication
│   │   │   └── ewaste.py      # E-waste, Category, Collection models
│   │   ├── routes/            # API endpoints
│   │   │   ├── auth.py        # Authentication routes
│   │   │   ├── main.py        # Main page routes
│   │   │   └── ewaste.py      # E-waste management routes
│   │   └── utils/             # Utility functions
│   ├── requirements.txt       # Python dependencies
│   ├── run.py                 # Application entry point
│   └── init_sample_data.py    # Sample data generator
├── frontend/                   # Frontend templates and assets
│   ├── templates/             # HTML templates
│   │   ├── base.html          # Base template
│   │   ├── login.html         # Login page
│   │   ├── register.html      # Registration page
│   │   └── dashboard.html     # Main dashboard
│   └── static/                # Static assets
│       ├── css/
│       │   └── style.css      # Custom styles
│       └── js/
│           └── app.js         # JavaScript functionality
├── .env.example               # Environment variables template
├── start.py                   # Quick start script
└── README.md                  # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Option 1: Quick Setup (Recommended)
```bash
# Clone or download the project
cd e-waste

# Install dependencies
cd backend
pip install -r requirements.txt

# Run the application
python run.py
```

### Option 2: Manual Setup
```bash
# Navigate to project directory
cd e-waste/backend

# Install Python dependencies
pip install -r requirements.txt

# Initialize database and start server
python run.py
```

## 📋 Detailed Setup Instructions

### 1. Install Dependencies
```bash
cd backend
pip install -r requirements.txt
```

**Required packages:**
- Flask 2.3.3
- Flask-SQLAlchemy 3.0.5
- Flask-JWT-Extended 4.5.3
- Flask-CORS 4.0.0
- Flask-Bcrypt 1.0.1
- And more (see requirements.txt)

### 2. Environment Configuration (Optional)
```bash
# Copy environment template
cp .env.example .env

# Edit .env file with your settings (optional for development)
```

### 3. Run the Application
```bash
# From the backend directory
python run.py
```

The application will:
- Create the database automatically
- Initialize default e-waste categories
- Start the Flask development server
- Be available at: http://localhost:5000

### 4. Add Sample Data (Optional)
```bash
# In a new terminal, from backend directory
python init_sample_data.py
```

This creates sample users and e-waste items for testing:
- **Username**: `john_doe` | **Password**: `password123`
- **Username**: `jane_smith` | **Password**: `password123`
- **Username**: `admin_user` | **Password**: `admin123`

## 🖥️ Using the Application

### First Time Setup
1. Open your browser and go to: http://localhost:5000
2. Click "Create Account" to register a new user
3. Fill in your details and create your account
4. You'll be automatically logged in and redirected to the dashboard

### Adding E-waste Items
1. From the dashboard, click "Add E-Waste Item"
2. Fill in item details (name, category, condition, etc.)
3. Click "Add Item" to save
4. View your items on the dashboard

### Dashboard Features
- **Statistics Cards**: View total items, collections, and recycling progress
- **Quick Actions**: Fast access to common functions
- **Recent Items**: See your latest registered e-waste items
- **Environmental Impact**: Track your contribution to sustainability

## 🛠️ Development

### Project Architecture
- **Backend**: Flask with SQLAlchemy ORM
- **Database**: SQLite (development) / PostgreSQL (production ready)
- **Authentication**: JWT tokens with Bcrypt password hashing
- **Frontend**: Server-side rendered templates with modern JavaScript
- **Styling**: Bootstrap 5 with custom CSS

### API Endpoints
- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login
- `GET /api/auth/profile` - Get user profile
- `GET /api/ewaste/categories` - List e-waste categories
- `GET /api/ewaste/items` - List user's e-waste items
- `POST /api/ewaste/items` - Create new e-waste item
- `PUT /api/ewaste/items/<id>` - Update e-waste item
- `DELETE /api/ewaste/items/<id>` - Delete e-waste item

### Database Models
- **User**: Authentication and profile information
- **EWasteCategory**: Types of electronic waste
- **EWasteItem**: Individual e-waste items
- **Collection**: Scheduled pickups and collections

## 📱 Mobile & PWA Features

The application is fully optimized for mobile devices and can be installed as a Progressive Web App (PWA):

### Mobile Optimizations
- **Responsive Design**: Adapts to all screen sizes (phones, tablets, desktops)
- **Touch-Friendly Interface**: All buttons and interactive elements are optimized for touch (44px minimum)
- **Mobile Forms**: Optimized input fields with appropriate keyboards and validation
- **Gesture Support**: Swipe gestures for navigation and pull-to-refresh functionality
- **Haptic Feedback**: Vibration feedback on supported devices
- **Network Monitoring**: Offline detection with user notifications

### PWA Features
- **App Installation**: Can be installed on home screen like a native app
- **Offline Support**: Service worker provides caching and offline functionality
- **App Icons**: Custom icons for different device sizes (16px to 512px)
- **Splash Screen**: Native app-like loading experience
- **Manifest File**: Complete PWA manifest with theme colors and display modes

### Device-Specific Features
- **iOS Safari**: Optimized for iPhone and iPad with proper meta tags and touch icons
- **Android Chrome**: Full PWA support with install prompts and standalone mode
- **Desktop**: Enhanced experience with keyboard shortcuts and hover effects
- **Tablet**: Optimized layouts for medium-sized screens

## 🔧 Troubleshooting

### Common Issues

**1. Module not found errors**
```bash
# Make sure you're in the backend directory
cd backend
python run.py
```

**2. Port already in use**
```bash
# Change port in run.py or kill existing process
# Windows: netstat -ano | findstr :5000
# Linux/Mac: lsof -ti:5000 | xargs kill
```

**3. Database errors**
```bash
# Delete existing database and restart
rm ewaste.db
python run.py
```

### Development Mode
The application runs in debug mode by default, which provides:
- Automatic reloading on code changes
- Detailed error messages
- Interactive debugger

## 📱 How to Use the Dashboard Features

### 1. **View All Items** 
- Click "View All Items" to navigate to `/items`
- View, edit, delete, and manage all your e-waste items
- Filter by status (registered, collected, processed, recycled) and category
- Search items by name, brand, or model
- Schedule collections directly from item cards

### 2. **Schedule Collection**
- Click "Schedule Collection" to navigate to `/collections`
- View all your scheduled collections with status tracking
- Schedule new collections by selecting items, date, and time
- Cancel or modify existing collection appointments
- Track collection status from scheduled to completed

### 3. **Edit Profile**
- Click "Edit Profile" to navigate to `/profile`
- Update personal information (name, phone, address)
- Change password with current password verification
- View account statistics and activity summary
- Manage account preferences and settings

### 4. **AI Waste Scanner** 🤖
- Click "AI Waste Scanner" to open the scanner modal
- Upload a photo of any waste item
- Get AI-powered classification and bin recommendations
- See environmental impact (CO₂, energy, water savings)
- View disposal instructions and recycling tips

### 5. **Report Issue** 📝
- Click "Report Issue" to open the complaint modal
- Report problems like missed pickups, overflowing bins, service delays
- Attach photos for better issue documentation
- Track complaint status and resolution
- Set priority levels (low, medium, high, urgent)

### 6. **Community Feed** 👥
- Navigate to "Community" in the top navbar
- Share eco-hacks, DIY crafts, cleanup stories
- Upload photos with your posts
- Like and comment on community posts
- Filter by post type and search content

### 7. **Analytics Dashboard** 📊
- Navigate to "Analytics" in the top navbar
- View personal recycling statistics and trends
- See community leaderboards (top recyclers, scanners, contributors)
- Track daily activity and category breakdowns
- Monitor AI scanner accuracy and feedback

## 🌍 Production Deployment

For production deployment:

1. **Set environment variables:**
```bash
export FLASK_ENV=production
export SECRET_KEY=your-secure-secret-key
export DATABASE_URL=postgresql://user:pass@localhost/ewaste_db
```

2. **Use a production WSGI server:**
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 "app:create_app()"
```

3. **Set up a reverse proxy** (nginx recommended)

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📞 Support

If you encounter any issues or have questions:
1. Check the troubleshooting section above
2. Review the code comments and documentation
3. Create an issue in the project repository

---

**Happy E-Waste Management! 🌱♻️**
