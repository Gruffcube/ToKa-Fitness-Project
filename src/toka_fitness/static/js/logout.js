const logoutButton = document.getElementById('logout-button');

logoutButton.addEventListener('click', async () => {
    console.log("clicked")

    await fetch("/logout", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({})
    });
    window.location.replace("/");
});