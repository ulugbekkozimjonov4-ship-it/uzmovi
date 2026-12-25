document.addEventListener("DOMContentLoaded", function () {
  const toggle = document.querySelector(".password-toggle");
  const password = document.getElementById("id_password");

  if (!toggle || !password) {
    return;
  }

  toggle.addEventListener("click", function () {
    const showPassword = password.type === "password";
    password.type = showPassword ? "text" : "password";
    toggle.setAttribute("aria-pressed", String(showPassword));
    toggle.setAttribute(
      "aria-label",
      showPassword ? "Parolni yashirish" : "Parolni ko‘rsatish",
    );
  });
});
