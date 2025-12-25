document.getElementById("login-btn").addEventListener("click", () => {
    const email = document.getElementById("email").value.trim();
    const password = document.getElementById("password").value.trim();
    const errorMsg = document.getElementById("error-msg");

    if (!email || !password) {
        errorMsg.textContent = "Please enter both email and password.";
        return;
    }

    // Placeholder login logic
    errorMsg.textContent = "";
    alert("Logged in as: " + email);
});

document.getElementById("cta-btn").addEventListener("click", () => {
    window.scrollTo({ top: 600, behavior: "smooth" });
});
