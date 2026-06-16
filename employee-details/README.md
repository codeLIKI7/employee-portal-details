# Employee Details Portal

A simple, responsive web portal to view and manage employee information. Built with Python and vanilla JavaScript.

## 🎯 Features

- **Search Functionality**: Find employees by name or email
- **Department Filtering**: Filter employees by department
- **Responsive Design**: Works on mobile, tablet, and desktop
- **Statistics Dashboard**: View total employees, departments, and average salary
- **Professional UI**: Modern gradient design with hover effects

## 📁 Project Structure

```
employee-details-site/
├── generate_site.py      # Python script that generates the HTML
├── index.html            # Generated employee portal (output)
├── README.md             # This file
└── .gitignore           # Git ignore file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.6+
- Git

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/employee-details-site.git
   cd employee-details-site
   ```

2. **Generate the HTML file**
   ```bash
   python generate_site.py
   ```

3. **View locally** (optional)
   ```bash
   # On macOS/Linux
   open index.html
   
   # On Windows
   start index.html
   ```

## 📝 How to Add/Modify Employees

Edit the `employees` list in `generate_site.py`:

```python
employees = [
    {
        "id": 1,
        "name": "Your Name",
        "email": "email@company.com",
        "department": "Engineering",
        "position": "Developer",
        "salary": 50000,
        "joining_date": "2023-01-15"
    },
    # Add more employees here
]
```

After editing, regenerate: `python generate_site.py`

## 🔗 Deploy to GitHub Pages

1. **Create GitHub Repository**
   - Go to github.com and create a new repository
   - Name it: `employee-details-site`

2. **Push to GitHub**
   ```bash
   git add .
   git commit -m "Initial commit: Employee portal setup"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/employee-details-site.git
   git push -u origin main
   ```

3. **Enable GitHub Pages**
   - Go to repository Settings → Pages
   - Source: Deploy from a branch
   - Branch: main
   - Folder: / (root)
   - Save

4. **Visit your site**
   - Your site will be live at: `https://YOUR_USERNAME.github.io/employee-details-site/`

## 🛠️ Technologies Used

- **Backend**: Python 3
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Hosting**: GitHub Pages
- **Version Control**: Git

## 📊 Features Explained

| Feature | Description |
|---------|-------------|
| Search | Real-time search across name and email fields |
| Filter | Dropdown filter by department |
| Stats | Displays total count, department count, and average salary |
| Cards | Employee info in beautiful card layout |
| Responsive | Mobile-friendly design |

## 🎓 Learning Points

This project demonstrates:
- Static site generation with Python
- Git workflow and GitHub deployment
- Responsive web design
- JavaScript DOM manipulation
- API-like data structure (JSON)

## 📈 Future Enhancements

- Connect to a real REST API
- Add database backend (PostgreSQL, MongoDB)
- Implement authentication
- Add sorting options
- Export to CSV/PDF
- Add employee editing capability

## 📧 Contact

For questions or issues, create a GitHub issue in the repository.

---

**Made with ❤️ using Python and JavaScript**
