document.addEventListener("click", async (e) => {
  const button = e.target.closest("[data-copy]");
  if (!button) return;
  const toast = document.getElementById("toast");
  try {
    await navigator.clipboard.writeText(button.dataset.copy);
    toast.textContent = "Copied";
  } catch (err) {
    toast.textContent = "Copy failed, select the text instead";
  }
  toast.classList.add("show");
  setTimeout(() => toast.classList.remove("show"), 1400);
});
