const API_URL = "http://localhost:8000"; // backend URL

// Helper to store token
function setToken(token) { localStorage.setItem("token", token); }
function getToken() { return localStorage.getItem("token"); }
function removeToken() { localStorage.removeItem("token"); }

// -------- Register --------
const registerForm = document.getElementById("registerForm");
if (registerForm) {
    registerForm.addEventListener("submit", async (e) => {
        e.preventDefault();
        const username = document.getElementById("regUsername").value;
        const password = document.getElementById("regPassword").value;

        try {
            const res = await fetch(`${API_URL}/register`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ username, password }),
            });
            if (!res.ok) throw new Error(await res.text());
            alert("Registration successful! Go to login.");
            window.location.href = "login.html";
        } catch (err) {
            alert("Error: " + err.message);
        }
    });
}

// -------- Login --------
const loginForm = document.getElementById("loginForm");
if (loginForm) {
    loginForm.addEventListener("submit", async (e) => {
        e.preventDefault();
        const username = document.getElementById("loginUsername").value;
        const password = document.getElementById("loginPassword").value;

        try {
            const res = await fetch(`${API_URL}/login`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ username, password }),
            });
            if (!res.ok) throw new Error("Invalid credentials");
            const data = await res.json();
            setToken(data.access_token);
            window.location.href = "translate.html";
        } catch (err) {
            alert("Error: " + err.message);
        }
    });
}

// -------- Translate (JWT protected) --------
const translateForm = document.getElementById("translateForm");
if (translateForm) {
    translateForm.addEventListener("submit", async (e) => {
        e.preventDefault();
        const text = document.getElementById("sourceText").value;
        const direction = document.getElementById("direction").value;
        const token = getToken();
        if (!token) {
            alert("You must login first!");
            window.location.href = "login.html";
            return;
        }

        try {
            const res = await fetch(`${API_URL}/translate`, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                    "Authorization": "Bearer " + token,
                },
                body: JSON.stringify({ text, direction }),
            });
            if (!res.ok) throw new Error(await res.text());
            const data = await res.json();
            document.getElementById("result").innerHTML = `<strong>Translation:</strong> ${data.translated_text}`;
        } catch (err) {
            alert("Error: " + err.message);
        }
    });
}

// -------- Logout --------
const logoutBtn = document.getElementById("logoutBtn");
if (logoutBtn) {
    logoutBtn.addEventListener("click", () => {
        removeToken();
        window.location.href = "login.html";
    });
}
