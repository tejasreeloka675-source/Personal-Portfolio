# Tejasree - Personal Portfolio Website

A modern, professional portfolio website showcasing projects, skills, and experience in AI/ML and full-stack development.

## 🎨 Features

✨ **Modern Design**
- Professional color scheme (Deep Blue & Teal)
- Responsive design (mobile-friendly)
- Smooth animations and transitions
- Beautiful gradient backgrounds

📱 **Sections**
- Hero section with social media links
- Detailed about me
- Technical skills with progress bars
- Soft skills showcase
- Project portfolio with descriptions
- Education information
- Contact section
- Professional footer

⚙️ **Technology Stack**
- **Frontend**: HTML5, CSS3, JavaScript
- **Backend**: Node.js with Express.js (http module)
- **Styling**: Modern CSS with flexbox and grid
- **Icons**: Font Awesome 6.4.0
- **Fonts**: Google Poppins font family

## 🚀 Quick Start

### Option 1: Using Node.js (Recommended)

1. **Install Node.js and npm**
   - Download from [nodejs.org](https://nodejs.org/)
   - Verify installation: `node --version` and `npm --version`

2. **Start the server**
   ```bash
   cd portfolio
   npm start
   # or directly with node
   node server.js
   ```

3. **Access the website**
   - Open your browser and go to: `http://localhost:3000`

### Option 2: Using Python (Static Files Only)

If you only want to view static content:

```bash
cd portfolio/public
python -m http.server 3000
```

Then open: `http://localhost:3000`

**Note**: This option won't load dynamic API data. Use Node.js for full functionality.

## 📁 Project Structure

```
portfolio/
├── package.json          # Node.js configuration
├── server.js             # Express server with API endpoints
├── public/
│   ├── index.html        # Main HTML file
│   ├── style.css         # Complete styling
│   └── script.js         # JavaScript functionality
└── README.md             # This file
```

## 🔧 Configuration

### Update Your Information

Edit `server.js` to customize:

1. **Profile Information**
   ```javascript
   const profile = {
     name: "Your Name",
     role: "Your Role",
     about: "Your bio...",
     education: { /* your education */ },
     techSkills: [ /* your skills */ ],
     softSkills: [ /* your soft skills */ ]
   };
   ```

2. **Projects**
   ```javascript
   const projects = [
     {
       id: 1,
       title: "Project Name",
       technologies: "Tech1, Tech2",
       description: "Project description..."
     }
   ];
   ```

### Update Contact Links

In `index.html`, find and update:
- Email: `href="mailto:your-email@example.com"`
- GitHub: `href="https://github.com/your-username"`
- LinkedIn: `href="https://linkedin.com/in/your-profile"`
- Twitter: `href="https://twitter.com/your-handle"`

## 🎯 Sections Overview

### Hero Section
- Professional introduction
- Call-to-action buttons
- Social media links
- Professional image

### About Section
- Detailed biography
- Education background
- Key focus areas

### Skills Section
- **Technical Skills**
  - Programming Languages (Python, JavaScript, C)
  - Database & Backend (SQL, MySQL, Node.js)
  - Frontend Development (HTML, CSS, UI/UX)
  - AI/ML & Core Concepts

- **Soft Skills**
  - Teamwork
  - Communication
  - Problem-Solving
  - Leadership
  - And more...

### Projects Section
Features 4 major projects:
1. Learning Management System (LMS)
2. Uncertainty-Aware Decision Support System
3. Deadlock Prevention in Airline Reservation System
4. Campus Placement Recruitment System

### Education Section
- Degree details
- University information
- Academic achievements

### Contact Section
- Email contact
- Social media connections
- Professional networking links

## 🎨 Color Scheme

```css
Primary:      #1e3c72  (Deep Blue)
Secondary:    #2a5298  (Medium Blue)
Accent:       #00b4db  (Teal)
Background:   #f8f9fa  (Light Gray)
Text:         #2c3e50  (Dark Gray)
```

## 📱 Responsive Breakpoints

- **Desktop**: Full featured layout
- **Tablet** (≤1024px): Optimized grid layouts
- **Mobile** (≤768px): Single column layouts
- **Small Mobile** (≤540px): Minimal spacing, full-width buttons

## 🚀 Deployment

### Option 1: Heroku
1. Create account on [heroku.com](https://heroku.com)
2. Install Heroku CLI
3. Run: `heroku create your-app-name`
4. Push to Heroku: `git push heroku main`

### Option 2: Netlify
1. Push your `public/` folder to Netlify
2. Configure for static hosting

### Option 3: Vercel
1. Connect your GitHub repository
2. Deploy automatically on push

## 📝 API Endpoints

The Node.js server provides two API endpoints:

```
GET /api/profile   - Returns profile and skills data
GET /api/projects  - Returns all projects
```

## 🔒 Security Notes

- The server includes path traversal protection
- MIME types are properly set
- No sensitive data is exposed

## 💡 Customization Tips

1. **Change Colors**: Update CSS variables in `:root`
2. **Modify Layout**: Adjust grid columns in CSS
3. **Add Sections**: Create new card elements in HTML
4. **Update Images**: Replace image URLs in script.js
5. **Add Animations**: Create new @keyframes in CSS

## 📞 Support

For issues or questions:
- Check server logs in terminal
- Verify Node.js is running
- Ensure port 3000 is not in use
- Clear browser cache (Ctrl+Shift+Del)

## 📄 License

This project is open source and available under the MIT License.

## 👨‍💼 About

Built by **Tejasree** - B.Tech Student specializing in AI/ML at Aurora University

---

**Made with ❤️ and ☕**
