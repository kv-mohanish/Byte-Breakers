document.getElementById("submitButton")?.addEventListener("click", async (event) => {
  const button = event.currentTarget;
  const answers = Object.fromEntries(Array.from({length: 5}, (_, i) => {
    const key = `q${i + 1}`;
    return [key, document.querySelector(`input[name="${key}"]:checked`)?.value];
  }));
  if (Object.values(answers).some(value => value === undefined)) {
    alert("Please answer all five questions.");
    return;
  }
  button.disabled = true;
  try {
    const response = await fetch("/submit_exam", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify(answers)
    });
    if (!response.ok) throw new Error("Submission failed.");
    window.location.assign("/submission_success");
  } catch {
    alert("Could not submit the quiz. Please try again.");
    button.disabled = false;
  }
});
