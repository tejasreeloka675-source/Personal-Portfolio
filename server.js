const http = require("http");
const fs = require("fs");
const path = require("path");
const PORT = process.env.PORT || 3000;
const publicDir = path.join(__dirname, "public");

const profile = {
  name: "Tejasree",
  role: "AI/ML Student & Full-Stack Developer",
  about:
    "I am a B.Tech student specializing in Artificial Intelligence and Machine Learning from Hyderabad. I enjoy building practical web projects with clean interfaces, strong logic, and database-backed workflows.",
  email: "tejasreeloka675@gmail.com",
  phone: "+91 8309171753",
  location: "Hyderabad, India",
  education: {
    degree: "B.Tech",
    specialization: "Artificial Intelligence and Machine Learning",
    institution: "CSE (AI & ML)"
  },
  techSkills: [
    "Python",
    "SQL",
    "MySQL",
    "Data Structures",
    "HTML & CSS",
    "JavaScript",
    "Web Development"
  ],
  softSkills: [
    "Teamwork",
    "Time Management",
    "Leadership",
    "Effective Communication",
    "Critical Thinking",
    "Problem-Solving",
    "Quick Learner"
  ]
};

const projects = [
  {
    id: 1,
    title: "Learning Management System (LMS)",
    technologies: "SQL, DBMS",
    description:
      "Developed a database-driven LMS to manage courses, student records, and assessments with efficient data storage and retrieval."
  },
  {
    id: 2,
    title: "Uncertainty-Aware Decision Support System",
    technologies: "Python, AI Concepts",
    description:
      "Built a decision support system to handle uncertain data and improve decision-making using basic AI techniques."
  },
  {
    id: 3,
    title: "Deadlock Prevention in Airline Reservation System",
    technologies: "C, Operating Systems",
    description:
      "Implemented deadlock prevention techniques to manage resource allocation and ensure safe execution in an airline reservation system."
  },
  {
    id: 4,
    title: "Campus Placement Recruitment System",
    technologies: "Web Development, SQL",
    description:
      "Created a recruitment workflow system to streamline placement data management and student-company coordination."
  }
];

function sendJson(res, statusCode, payload) {
  res.writeHead(statusCode, { "Content-Type": "application/json" });
  res.end(JSON.stringify(payload));
}

function getContentType(filePath) {
  const ext = path.extname(filePath).toLowerCase();
  const map = {
    ".html": "text/html; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".js": "application/javascript; charset=utf-8",
    ".json": "application/json; charset=utf-8",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".svg": "image/svg+xml"
  };
  return map[ext] || "text/plain; charset=utf-8";
}

const server = http.createServer((req, res) => {
  const { url = "/" } = req;

  if (url === "/api/profile") {
    return sendJson(res, 200, profile);
  }

  if (url === "/api/projects") {
    return sendJson(res, 200, projects);
  }

  const safePath = url === "/" ? "/index.html" : url;
  const filePath = path.join(publicDir, safePath);

  if (!filePath.startsWith(publicDir)) {
    res.writeHead(403);
    res.end("Forbidden");
    return;
  }

  fs.readFile(filePath, (err, content) => {
    if (err) {
      fs.readFile(path.join(publicDir, "index.html"), (fallbackErr, fallbackContent) => {
        if (fallbackErr) {
          res.writeHead(404);
          res.end("Not found");
          return;
        }
        res.writeHead(200, { "Content-Type": "text/html; charset=utf-8" });
        res.end(fallbackContent);
      });
      return;
    }

    res.writeHead(200, { "Content-Type": getContentType(filePath) });
    res.end(content);
  });
});

server.listen(PORT, () => {
  console.log(`Server running on http://localhost:${PORT}`);
});
