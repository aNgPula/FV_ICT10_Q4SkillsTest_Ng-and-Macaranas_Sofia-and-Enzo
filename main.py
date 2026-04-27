from pyscript import document, display
import logging
logging.getLogger('matplotlib').setLevel(logging.ERROR)

import matplotlib.pyplot as plt




# List of days
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

# Store absences for each day (starting at 0)
absences = [0, 0, 0, 0, 0]


# Function runs when user clicks "Submit"
def submit_attendance(event):

    # Get selected day from dropdown
    day = document.querySelector("#day").value

    # Get input value (absences)
    absence_input = document.querySelector("#absences").value

    # Check if input is empty
    if absence_input == "":
        document.querySelector("#message").innerHTML = "Please enter number of absences."
        return

    # Convert input to integer
    absence = int(absence_input)

    # Find index of selected day
    index = days.index(day)

    # Store absence value in the correct position
    absences[index] = absence

    # Show success message
    document.querySelector("#message").innerHTML = "Attendance updated!"

    # Update the graph
    create_graph()


# Function to create/update the graph
def create_graph():

    # Clear previous graph inside the box
    document.querySelector("#graph").innerHTML = ""

   # "fig" is the whole graph (figure)
   # "ax" (short for axes) is the area where the graph is drawn
   # we use "ax" to control the graph (lines, labels, title, etc.)
    fig, ax = plt.subplots(figsize=(6, 4))

    # Set Y-axis to show even numbers only (2,4,6,8,...)
    ax.set_yticks(range(2, max(absences) + 2, 2))

    # Plot the data (line graph)
    ax.plot(days, absences, marker="o")

    # Set graph title
    ax.set_title("Weekly Attendance (Absences)")

    # Label Y-axis
    ax.set_ylabel("Absences")

    # Add grid lines
    ax.grid(True)

    # Adjust spacing so it looks clean
    fig.tight_layout()

    # Display the graph inside the HTML div with id="graph"
    display(fig, target="graph", append=False)

    # Close figure to prevent duplicates/memory issues
    plt.close(fig)


# Show graph when page loads (initial empty graph)
create_graph()