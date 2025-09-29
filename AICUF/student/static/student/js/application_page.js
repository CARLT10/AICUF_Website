// Script for application from
//
document.addEventListener("DOMContentLoaded", function () {
  const form = document.getElementById("applicationForm");
  const steps = document.querySelectorAll(".step");
  const formSteps = document.querySelectorAll(".form-step");
  const prevBtn = document.getElementById("prevBtn");
  const nextBtn = document.getElementById("nextBtn");
  const submitBtn = document.getElementById("submitBtn");
  let currentStep = 0;

  const MAX_FILE_SIZE = 2 * 1024 * 1024; // 2MB in bytes

  // Function to validate Step 1 (Personal Information)
  function validatePersonalStep() {
    const fullName = document.getElementById("fullName");
    const phoneNumber = document.getElementById("phoneNumber");
    const email = document.getElementById("email");
    const day = document.getElementById("day");
    const month = document.getElementById("month");
    const year = document.getElementById("year");
    let isValid = true;

    // Full Name Validation
    if (fullName.value.trim() === "") {
      document.getElementById("fullNameError").textContent =
        "Please enter your full name";
      isValid = false;
    } else {
      document.getElementById("fullNameError").textContent = "";
    }

    // Phone Number Validation
    const phoneRegex = /^\+91\d{10}$/;
    if (!phoneRegex.test(phoneNumber.value)) {
      document.getElementById("phoneNumberError").textContent =
        "Please enter a valid Indian phone number (+91 followed by 10 digits)";
      isValid = false;
    } else {
      document.getElementById("phoneNumberError").textContent = "";
    }

    // Email Validation
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(email.value)) {
      document.getElementById("emailError").textContent =
        "Please enter a valid email address";
      isValid = false;
    } else {
      document.getElementById("emailError").textContent = "";
    }

    // Date of Birth Validation
    const daysInMonth = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
    const enteredDay = parseInt(day.value);
    const enteredMonth = parseInt(month.value);
    const enteredYear = parseInt(year.value);

    if (isNaN(enteredDay) || isNaN(enteredMonth) || isNaN(enteredYear)) {
      document.getElementById("dobError").textContent =
        "Please enter a valid date";
      isValid = false;
    } else if (
      enteredMonth < 1 ||
      enteredMonth > 12 ||
      enteredDay < 1 ||
      enteredDay > daysInMonth[enteredMonth - 1] ||
      enteredYear < 1900 ||
      enteredYear > 2024
    ) {
      document.getElementById("dobError").textContent =
        "Please enter a valid date";
      isValid = false;
    } else {
      document.getElementById("dobError").textContent = "";
    }

    return isValid;
  }

  // Function to validate Step 2 (College Details)
  function validateCollegeStep() {
    const fields = [
      "registerNumber",
      "course",
      "department",
      "address",
      "shifts",
    ];
    let isValid = true;

    fields.forEach((id) => {
      const field = document.getElementById(id);
      const errorElement = document.getElementById(id + "Error");

      if (!field) {
          console.error(`Field with id ${id} not found`);
          return;
      }

      if (field.value.trim() === "") {
        field.style.border = "2px solid red";
        if (errorElement) errorElement.textContent = "This field is required";
        isValid = false;
      } else {
        field.style.border = "";
        if (errorElement) errorElement.textContent = "";
      }
    });

    return isValid;
  }

  // Function to validate Step 3 (Declaration)
  function validateFinalStep() {
    const profilePicture = document.getElementById("profilePicture").files[0];
    const declarationForm = document.getElementById("declarationForm").files[0];

    if (!profilePicture || !declarationForm) {
      alert(
        "Please upload both your profile picture and the declaration form."
      );
      return false;
    }

    if (profilePicture.size > MAX_FILE_SIZE) {
      alert("Profile picture size exceeds 2MB. Please upload a smaller file.");
      document.getElementById("profilePicture").value = ""; // Reset file input
      return false;
    }

    if (declarationForm.size > MAX_FILE_SIZE) {
      alert("Declaration form size exceeds 2MB. Please upload a smaller file.");
      document.getElementById("declarationForm").value = ""; // Reset file input
      return false;
    }

    return true;
  }

  // Function to update progress steps
  function updateProgressSteps() {
    steps.forEach((step, index) => {
      step.classList.toggle("active", index <= currentStep);
    });
  }

  // Function to update buttons
  function updateButtons() {
    prevBtn.disabled = currentStep === 0;
    nextBtn.style.display =
      currentStep < formSteps.length - 1 ? "block" : "none";
    submitBtn.style.display =
      currentStep === formSteps.length - 1 ? "block" : "none";
  }

  // Next button click event
  nextBtn.addEventListener("click", function () {
    if (currentStep === 0 && !validatePersonalStep()) {
      return; // Prevent proceeding if validation fails
    }

    if (currentStep === 1 && !validateCollegeStep()) {
      return; // Prevent proceeding if validation fails
    }

    if (currentStep < formSteps.length - 1) {
      formSteps[currentStep].classList.remove("active");
      currentStep++;
      formSteps[currentStep].classList.add("active");
      updateProgressSteps();
      updateButtons();
    }
  });

  // Previous button click event
  prevBtn.addEventListener("click", function () {
    if (currentStep > 0) {
      formSteps[currentStep].classList.remove("active");
      currentStep--;
      formSteps[currentStep].classList.add("active");
      updateProgressSteps();
      updateButtons();
    }
  });

  // Form submit event
  form.addEventListener("submit", function (e) {
    if (!validateFinalStep()) {
      e.preventDefault();
    } else {
      alert("Form submitted successfully!");
    }
  });

  // Initialize form
  updateButtons();
});

// Scripy for download

document.getElementById("declaration").addEventListener("change", function () {
  document.getElementById("downloadBtn").disabled = !this.checked;
});

document.getElementById("downloadBtn").addEventListener("click", function () {
  const pdfUrl = this.getAttribute("data-pdf-url"); // Get PDF URL from button attribute
  const link = document.createElement("a");
  link.href = pdfUrl;
  link.download = "DeclarationForm.pdf";
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
});


// Script for header
const dropdownButton = document.querySelector(".dropbtn");
const hamburger = document.getElementById("hamburger");
const menu = document.getElementById("menu");

dropdownButton.addEventListener("click", (e) => {
  e.target.nextElementSibling.classList.toggle("show");
});

hamburger.addEventListener("click", () => {
  menu.classList.toggle("show");
  hamburger.classList.toggle("active");
});

window.addEventListener("click", (e) => {
  if (!e.target.closest(".dropdown")) {
    document.querySelectorAll(".dropdown-content").forEach((dropdown) => {
      dropdown.classList.remove("show");
    });
  }
});


//integration of date into one
document.addEventListener("DOMContentLoaded", function () {
  const dayInput = document.getElementById("day");
  const monthInput = document.getElementById("month");
  const yearInput = document.getElementById("year");
  const dobHiddenInput = document.getElementById("dob");
  const dobError = document.getElementById("dobError");

  function validateAndFormatDOB() {
      let day = dayInput.value.padStart(2, '0');  // Ensure two digits
      let month = monthInput.value.padStart(2, '0');
      let year = yearInput.value;

      // Validate if all fields are filled
      if (!day || !month || !year) {
          dobError.textContent = "Please enter a complete date.";
          return false;
      }

      // Create a Date object to check if it's valid
      let formattedDate = `${year}-${month}-${day}`;
      let dateObj = new Date(formattedDate);

      if (dateObj.getFullYear() != year || (dateObj.getMonth() + 1) != month || dateObj.getDate() != day) {
          dobError.textContent = "Invalid date! Please check the values.";
          return false;
      }

      dobError.textContent = ""; // Clear error if valid
      dobHiddenInput.value = formattedDate;
      return true;
  }

  // Validate on input change
  dayInput.addEventListener("input", validateAndFormatDOB);
  monthInput.addEventListener("input", validateAndFormatDOB);
  yearInput.addEventListener("input", validateAndFormatDOB);
});










