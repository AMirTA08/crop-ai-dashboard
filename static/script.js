document.addEventListener("DOMContentLoaded", () => {
  const tabButtons = document.querySelectorAll(".tab-btn");
  const forms = document.querySelectorAll(".form-card");

  tabButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      tabButtons.forEach((b) => b.classList.remove("active"));
      forms.forEach((f) => f.classList.remove("active-card"));

      btn.classList.add("active");
      document.getElementById(btn.dataset.target).classList.add("active-card");
    });
  });
});
