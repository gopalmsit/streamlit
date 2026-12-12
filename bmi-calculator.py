
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="BMI Calculator",
    page_icon="⚖️",
    layout="wide"
)

# Page heading
st.title("BMI Calculator")
st.write("Calculate your Body Mass Index")

st.divider()

# Create two columns
col1, col2 = st.columns([2, 1], gap="large")

# LEFT COLUMN - INPUT SECTION
with col1:

    st.subheader("Enter Your Details")

    # Input form
    with st.form("bmi_form"):

        name = st.text_input(
            "Enter your name",
            placeholder="Enter your name"
        )

        weight = st.number_input(
            "Enter your weight (kg)",
            min_value=1.0,
            max_value=300.0,
            value=66.0,
            step=0.5
        )

        height = st.number_input(
            "Enter your height (cm)",
            min_value=50.0,
            max_value=250.0,
            value=174.0,
            step=1.0
        )

        calculate = st.form_submit_button(
            "Calculate BMI",
            use_container_width=True
        )

    # BMI calculation
    if calculate:

        if not name.strip():
            st.warning("Please enter your name.")

        else:
            # Convert height from cm to metres
            height_m = height / 100

            # Calculate BMI
            bmi = weight / (height_m ** 2)

            # Determine BMI category
            if bmi < 18.5:
                category = "Underweight"
                message = "Your weight is below the normal range."
                result_type = "warning"

            elif bmi < 25:
                category = "Normal weight"
                message = "Your BMI is within the normal range."
                result_type = "success"

            elif bmi < 30:
                category = "Overweight"
                message = "Your BMI is above the normal range."
                result_type = "warning"

            else:
                category = "Obese"
                message = "Your BMI is in the obese range."
                result_type = "error"

            # Store results in session state
            st.session_state["bmi_result"] = {
                "name": name,
                "bmi": bmi,
                "category": category,
                "message": message,
                "result_type": result_type
            }

# RIGHT COLUMN - RESULT SECTION
with col2:

    st.subheader("Your BMI Result")

    if "bmi_result" in st.session_state:

        result = st.session_state["bmi_result"]

        st.write(f"Hello, {result['name']}!")

        st.metric(
            label="Your Body Mass Index",
            value=f"{result['bmi']:.2f}"
        )

        st.subheader(result["category"])

        if result["result_type"] == "success":
            st.success(result["message"])

        elif result["result_type"] == "warning":
            st.warning(result["message"])

        else:
            st.error(result["message"])

    else:
        st.info("Your BMI result will appear here.")

# Footer
st.divider()
st.caption("BMI Calculator | Built with Python and Streamlit")
