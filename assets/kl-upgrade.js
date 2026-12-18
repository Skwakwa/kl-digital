/* KL Digital — enquiry form
   The form does not send data to a KL Digital server.
   It prepares a message and opens WhatsApp; the visitor must press Send there. */
(() => {
  "use strict";

  const form = document.querySelector("[data-kl-enquiry-form]");
  if (!form) return;

  const status = form.querySelector("[data-kl-form-status]");
  const submitButton = form.querySelector('button[type="submit"]');
  const destination = "27658772518";

  document.querySelectorAll("[data-service-choice]").forEach((link) => {
    link.addEventListener("click", () => {
      const serviceSelect = form.querySelector('[name="service"]');
      const requested = link.getAttribute("data-service-choice");
      if (!serviceSelect || !requested) return;
      const matchingOption = Array.from(serviceSelect.options).find(
        (option) => option.textContent.trim().toLowerCase() === requested.trim().toLowerCase()
      );
      if (matchingOption) serviceSelect.value = matchingOption.value;
    });
  });

  form.addEventListener("submit", (event) => {
    event.preventDefault();

    if (!form.reportValidity()) return;

    const data = new FormData(form);
    const fields = [
      ["Name", data.get("name")],
      ["Business / organisation", data.get("business") || "Not provided"],
      ["Email", data.get("email") || "Not provided"],
      ["WhatsApp / phone", data.get("phone") || "Not provided"],
      ["Service", data.get("service")],
      ["Budget range", data.get("budget") || "Not decided"],
      ["Project details", data.get("details")]
    ];

    const message = [
      "Hello KL Digital. I would like to enquire about a project.",
      "",
      ...fields.map(([label, value]) => `${label}: ${String(value || "").trim()}`)
    ].join("\n");

    const url = `https://wa.me/${destination}?text=${encodeURIComponent(message)}`;
    if (status) {
      status.textContent = "Opening WhatsApp with your enquiry. Review the message and press Send in WhatsApp.";
    }
    if (submitButton) submitButton.disabled = true;

    const opened = window.open(url, "_blank", "noopener,noreferrer");
    if (!opened) window.location.href = url;

    window.setTimeout(() => {
      if (submitButton) submitButton.disabled = false;
    }, 1200);
  });
})();
