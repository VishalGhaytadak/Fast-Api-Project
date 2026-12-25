export function initializePasswordToggles() {
  document.querySelectorAll("[data-password-toggle]").forEach((button) => {
    const inputId = button.getAttribute("aria-controls");
    const input = inputId ? document.getElementById(inputId) : null;
    const eyeIcon = button.querySelector("[data-password-eye]");
    const eyeOffIcon = button.querySelector("[data-password-eye-off]");

    if (!(input instanceof HTMLInputElement) || !eyeIcon || !eyeOffIcon) {
      throw new Error("Password toggle requires a valid input and both eye icons.");
    }

    button.addEventListener("click", () => {
      const showPassword = input.type === "password";
      input.type = showPassword ? "text" : "password";
      button.setAttribute("aria-pressed", String(showPassword));
      button.setAttribute("aria-label", showPassword ? "Hide password" : "Show password");
      eyeIcon.hidden = showPassword;
      eyeOffIcon.hidden = !showPassword;
    });
  });
}
