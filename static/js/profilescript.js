const prevBtns = document.querySelectorAll(".btn-prev");
const nextBtns = document.querySelectorAll(".btn-next");
const progress = document.getElementById("progress");
const formSteps = document.querySelectorAll(".form-step");
const progressSteps = document.querySelectorAll(".progress-step");
const form = document.getElementById("onboardingForm");
const successMessage = document.getElementById("successMessage");

let formStepsNum = 0;

// Validation function
function validateCurrentStep() {
  const currentStep = formSteps[formStepsNum];
  const inputs = currentStep.querySelectorAll("input, select");
  let isValid = true;
  
  inputs.forEach((input) => {
    if (input.value.trim() === "") {
      isValid = false;
      input.style.borderColor = "#FF6B6B";
      input.style.backgroundColor = "#FFE5E5";
    } else {
      input.style.borderColor = "#E3F2FD";
      input.style.backgroundColor = "white";
    }
  });
  
  if (!isValid) {
    alert("Please fill in all required fields!");
  }
  
  return isValid;
}

// Handle "Next" Buttons
nextBtns.forEach((btn) => {
  btn.addEventListener("click", (e) => {
    e.preventDefault(); // Prevent default link behavior
    
    // Validate current step before moving to next
    if (validateCurrentStep()) {
      formStepsNum++;
      updateFormSteps();
      updateProgressbar();
    }
  });
});

// Handle "Back" Buttons
prevBtns.forEach((btn) => {
  btn.addEventListener("click", (e) => {
    e.preventDefault();
    formStepsNum--;
    updateFormSteps();
    updateProgressbar();
  });
});

// Handle Form Submission
form.addEventListener("submit", (e) => {
    e.preventDefault();
    
    // Validate final step before submission
    if (validateCurrentStep()) {
        // In a real app, you would send data to Python/Backend here
        
        // Hide form, Show success
        form.style.display = 'none';
        document.querySelector('.progress-container').style.display = 'none';
        document.querySelector('.header').style.display = 'none';
        successMessage.style.display = 'block';
    }
});

// Handle Enter key: advance if current step is valid, otherwise block
form.addEventListener("keydown", (e) => {
  if (e.key === "Enter") {
    e.preventDefault();

    // If current step is valid, go to next step or submit on final step
    if (validateCurrentStep()) {
      if (formStepsNum < formSteps.length - 1) {
        formStepsNum++;
        updateFormSteps();
        updateProgressbar();
      } else {
        // Final step: trigger form submission (will run submit handler)
        if (typeof form.requestSubmit === "function") {
          form.requestSubmit();
        } else {
          form.submit();
        }
      }
    }
  }
});

function updateFormSteps() {
  formSteps.forEach((formStep) => {
    formStep.classList.contains("form-step-active") &&
      formStep.classList.remove("form-step-active");
  });

  formSteps[formStepsNum].classList.add("form-step-active");
}

function updateProgressbar() {
  progressSteps.forEach((progressStep, idx) => {
    if (idx < formStepsNum + 1) {
      progressStep.classList.add("progress-step-active");
    } else {
      progressStep.classList.remove("progress-step-active");
    }
  });

  const progressActive = document.querySelectorAll(".progress-step-active");

  // Calculate width of the blue line
  // (Active Steps - 1) / (Total Steps - 1) * 100%
  progress.style.width =
    ((progressActive.length - 1) / (progressSteps.length - 1)) * 100 + "%";
}