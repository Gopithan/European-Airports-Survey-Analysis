"""
 European Airports Survey Analysis
A complete solution for analyzing European airport departure data from CSV files.
"""
from graphics import *
import csv
import math

# Global variables
data_list = []   # data_list An empty list to load and hold data from csv file

# Airport and airline data dictionaries
AIRPORTS = {
    'LHR': 'London Heathrow',
    'MAD': 'Madrid Adolfo Suárez-Barajas', 
    'CDG': 'Charles De Gaulle International',
    'IST': 'Istanbul Airport International',
    'AMS': 'Amsterdam Schiphol',
    'LIS': 'Lisbon Portela',
    'FRA': 'Frankfurt Main',
    'FCO': 'Rome Fiumicino',
    'MUC': 'Munich International',
    'BCN': 'Barcelona International'
}

AIRLINES = {
    'BA': 'British Airways',
    'AF': 'Air France',
    'AY': 'Finnair',
    'KL': 'KLM',
    'SK': 'Scandinavian Airlines',
    'TP': 'TAP Air Portugal',
    'TK': 'Turkish Airlines',
    'W6': 'Wizz Air',
    'U2': 'easyJet',
    'FR': 'Ryanair',
    'A3': 'Aegean Airlines',
    'SN': 'Brussels Airlines',
    'EK': 'Emirates',
    'QR': 'Qatar Airways',
    'IB': 'Iberia',
    'LH': 'Lufthansa'
}

def load_csv(CSV_chosen):
    """
    This function loads any csv file by name - set by the var 'selected_data_file' into the list "data_list"
    YOU DO NOT NEED TO CHANGE THIS BLOCK OF CODE
    """
    global data_list
    data_list = []  # Clear previous data
    try:
        with open(CSV_chosen, 'r') as file:
            csvreader = csv.reader(file)
            header = next(csvreader)
            for row in csvreader:
                data_list.append(row)
        return True
    except FileNotFoundError:
        print(f"File {CSV_chosen} not found. Please make sure it exists in the same directory.")
        return False

def validate_airport_code(code):
    """
    Validate airport code input
    Returns: (is_valid, error_message)
    """
    code = code.upper().strip()
    
    if len(code) != 3:
        return False, "Wrong code length - please enter a three-letter city code"
    
    if code not in AIRPORTS:
        return False, "Unavailable city code - please enter a valid city code"
    
    return True, code

def validate_year(year_input):
    """
    Validate year input
    Returns: (is_valid, error_message, year_value)
    """
    year_input = year_input.strip()
    
    if not year_input.isdigit():
        return False, "Wrong data type - please enter a four-digit year value", None
    
    year = int(year_input)
    
    if year < 2000 or year > 2025:
        return False, "Out of range - please enter a value from 2000 to 2025", None
    
    return True, "", year

def validate_airline_code(code):
    """
    Validate airline code input
    Returns: (is_valid, error_message, validated_code)
    """
    code = code.upper().strip()
    
    if code not in AIRLINES:
        return False, "Unavailable Airline code please try again", None
    
    return True, "", code

def validate_yes_no(response):
    """
    Validate Y/N input for program loop
    Returns: (is_valid, should_continue)
    """
    response = response.upper().strip()
    
    if response == 'Y':
        return True, True
    elif response == 'N':
        return True, False
    else:
        return False, None

def get_airport_input():
    """
    Get and validate airport code from user
    Returns: validated airport code
    """
    while True:
        code = input("Please enter the three-letter code for the departure city required: ")
        is_valid, message = validate_airport_code(code)
        
        if is_valid:
            return message  # message contains the validated code
        else:
            print(message)

def get_year_input():
    """
    Get and validate year from user
    Returns: validated year
    """
    while True:
        year_input = input("Please enter the year required in the format YYYY: ")
        is_valid, message, year = validate_year(year_input)
        
        if is_valid:
            return year
        else:
            print(message)

def analyze_data(airport_code, year):
    """
    Analyze the loaded data and calculate all required outcomes
    Returns: dictionary with all analysis results
    """
    results = {}
    
    # 1. Total number of departure flights
    results['total_flights'] = len(data_list)
    
    # 2. Flights from runway 1
    results['runway1_flights'] = sum(1 for row in data_list if row[8] == '1')
    
    # 3. Flights over 500 miles
    results['over_500_miles'] = sum(1 for row in data_list if int(row[5]) > 500)
    
    # 4. British Airways flights
    results['ba_flights'] = sum(1 for row in data_list if row[1].startswith('BA'))
    
    # 5. Flights departing in rain
    results['rain_flights'] = sum(1 for row in data_list if 'rain' in row[9].lower())
    
    # 6. Average departures per hour
    results['avg_per_hour'] = round(len(data_list) / 12, 2)
    
    # 7. Percentage of Air France flights
    af_flights = sum(1 for row in data_list if row[1].startswith('AF'))
    results['af_percentage'] = round((af_flights / len(data_list)) * 100, 2) if data_list else 0
    
    # 8. Percentage of delayed departures
    delayed = sum(1 for row in data_list if row[2] != row[3])  # Scheduled vs Actual departure
    results['delayed_percentage'] = round((delayed / len(data_list)) * 100, 2) if data_list else 0
    
    # 9. Total hours of rain
    # Extract hour from weather data and count unique hours with rain
    rain_hours = set()
    for row in data_list:
        if 'rain' in row[9].lower():
            hour = int(row[2].split(':')[0])  # Extract hour from scheduled departure
            rain_hours.add(hour)
    results['rain_hours'] = len(rain_hours)
    
    # 10. Most common destination(s)
    dest_counts = {}
    for row in data_list:
        dest_code = row[4]
        dest_name = AIRPORTS.get(dest_code, dest_code)
        dest_counts[dest_name] = dest_counts.get(dest_name, 0) + 1
    
    if dest_counts:
        max_count = max(dest_counts.values())
        most_common = [name for name, count in dest_counts.items() if count == max_count]
        results['common_destinations'] = most_common
    else:
        results['common_destinations'] = []
    
    return results

def display_results(airport_code, year, results):
    """
    Display analysis results in the required format
    """
    airport_name = AIRPORTS[airport_code]
    
    print("*" * 80)
    print(f"File {airport_code}{year}.csv selected - Planes departing {airport_name} {year}")
    print("*" * 80)
    
    print(f"The total number of flights from this airport was {results['total_flights']}")
    print(f"The total number of flights departing Runway one was {results['runway1_flights']}")
    print(f"The total number of departures of flights over 500 miles was {results['over_500_miles']}")
    print(f"There were {results['ba_flights']} British Airways flights from this airport")
    print(f"There were {results['rain_flights']} flights from this airport departing in rain")
    print(f"There was an average of {results['avg_per_hour']} flights per hour from this airport")
    print(f"Air France planes made up {results['af_percentage']}% of all departures")
    print(f"{results['delayed_percentage']}% of all departures were delayed")
    print(f"There were {results['rain_hours']} hours in which rain fell")
    
    destinations = results['common_destinations']
    if len(destinations) == 1:
        print(f"The most common destination is {destinations}")
    else:
        print(f"The most common destinations are {destinations}")

def save_results(airport_code, year, results):
    """
    Save results to text file, appending if file already exists
    """
    airport_name = AIRPORTS[airport_code]
    
    with open("results.txt", "a") as file:
        file.write("*" * 60 + "\n")
        file.write(f"Analysis Results for {airport_name} {year}\n")
        file.write("*" * 60 + "\n")
        file.write(f"Total flights: {results['total_flights']}\n")
        file.write(f"Runway 1 flights: {results['runway1_flights']}\n")
        file.write(f"Flights over 500 miles: {results['over_500_miles']}\n")
        file.write(f"British Airways flights: {results['ba_flights']}\n")
        file.write(f"Flights in rain: {results['rain_flights']}\n")
        file.write(f"Average per hour: {results['avg_per_hour']}\n")
        file.write(f"Air France percentage: {results['af_percentage']}%\n")
        file.write(f"Delayed percentage: {results['delayed_percentage']}%\n")
        file.write(f"Rain hours: {results['rain_hours']}\n")
        
        destinations = results['common_destinations']
        if len(destinations) == 1:
            file.write(f"Most common destination: {destinations[0]}\n")
        else:
            file.write(f"Most common destinations: {', '.join(destinations)}\n")
        file.write("\n")

def create_histogram(airport_code, year, airline_code):
    """
    Create a histogram showing flights per hour for the selected airline
    """
    # Count flights per hour for the selected airline
    hourly_counts = [0] * 12  # 12 hours (0-11)
    
    for row in data_list:
        if row[1].startswith(airline_code):
            hour = int(row[2].split(':')[0])  # Extract hour from scheduled departure
            if 0 <= hour < 12:  # Ensure hour is within 12-hour period
                hourly_counts[hour] += 1
    
    # Set up graphics window
    airport_name = AIRPORTS[airport_code]
    airline_name = AIRLINES[airline_code]
    
    win_width = 800
    win_height = 600
    margin = 80
    graph_width = win_width - 2 * margin
    graph_height = win_height - 2 * margin
    
    win = GraphWin(f"{airline_name} Departures - {airport_name} {year}", win_width, win_height)
    
    # Set coordinates for easier drawing
    win.setCoords(0, 0, win_width, win_height)
    
    # Title
    title = Text(Point(win_width/2, win_height - 30), 
                f"{airline_name} Departures from {airport_name} {year}")
    title.setSize(16)
    title.setStyle("bold")
    title.draw(win)
    
    # X-axis label
    x_label = Text(Point(win_width/2, 30), "Hour of Day (12-hour period)")
    x_label.setSize(12)
    x_label.draw(win)
    
    # Find maximum count for scaling
    max_count = max(hourly_counts) if hourly_counts else 1
    
    # Draw bars and labels
    bar_width = graph_width / 12
    for hour in range(12):
        count = hourly_counts[hour]
        
        # Calculate bar dimensions
        x_left = margin + hour * bar_width
        x_right = x_left + bar_width * 0.8  # 80% width for spacing
        bar_height = (count / max_count) * graph_height if max_count > 0 else 0
        
        # Draw bar
        bar = Rectangle(Point(x_left, margin), Point(x_right, margin + bar_height))
        bar.setFill("lightblue")
        bar.setOutline("darkblue")
        bar.setWidth(2)
        bar.draw(win)
        
        # Hour label
        hour_label = Text(Point(x_left + bar_width/2, margin - 20), f"{hour:02d}:00")
        hour_label.draw(win)
        
        # Count label on bar
        if count > 0:
            count_label = Text(Point(x_left + bar_width/2, margin + bar_height + 15), str(count))
            count_label.setSize(10)
            count_label.draw(win)
    
    # Y-axis label
    y_label = Text(Point(20, win_height/2), "Number of Flights")
    y_label.setSize(12)
    y_label.draw(win)
    
    # Wait for click to close
    instruction = Text(Point(win_width/2, 60), "Click anywhere to close")
    instruction.setSize(10)
    instruction.draw(win)
    
    win.getMouse()
    win.close()

def get_airline_input():
    """
    Get and validate airline code for histogram
    Returns: validated airline code
    """
    while True:
        code = input("Enter a two-character Airline code to plot a histogram: ")
        is_valid, message, validated_code = validate_airline_code(code)
        
        if is_valid:
            return validated_code
        else:
            print(message)

def main():
    """
    Main program function that orchestrates the entire workflow
    """
    print("European Airports Survey Analysis Program")
    print("=" * 50)
    
    while True:
        # Task A: Input Validation
        airport_code = get_airport_input()
        year = get_year_input()
        
        # Create filename and load data
        filename = f"{airport_code}{year}.csv"
        print(f"\nLoading file: {filename}")
        
        if not load_csv(filename):
            print("Failed to load file. Please try again with a different selection.")
            continue
        
        # Task B: Data Analysis and Display
        results = analyze_data(airport_code, year)
        display_results(airport_code, year, results)
        
        # Task C: Save Results
        save_results(airport_code, year, results)
        print(f"\nResults saved to results.txt")
        
        # Task D: Histogram
        airline_code = get_airline_input()
        create_histogram(airport_code, year, airline_code)
        
        # Task E: Program Loop
        while True:
            response = input("\nDo you want to select a new data file? Y/N: ")
            is_valid, should_continue = validate_yes_no(response)
            
            if is_valid:
                if should_continue:
                    print("\n" + "=" * 50)
                    break  # Break inner loop to start new analysis
                else:
                    print("Thank you. End of run")
                    return  # End program
            else:
                print("Please enter Y or N")

# Run the program
if __name__ == "__main__":
    main()