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
    // window.scrollTo({ top: 0, behavior: "smooth" });
    window.scrollTo(250, 110);
    console.log('CLICKED');
});


function changeContent(page){
    let main_page = document.getElementById('main-page');
    switch(page){
        case 'features':
            main_page.innerHTML = `
                <h1> FEATURES PAGE <h1>
            `; break;
        case 'pricing':
            main_page.innerHTML = `
                <h1> PRICING PAGE <h1>
            `; break;
        case 'support':
            main_page.innerHTML = `
                <h1> SUPPORT PAGE <h1>
            `; break;
        default:
            main_page.innerHTML = `
                <h1> PAGE NOT FOUND <h1>
            `; break;
    }
}


