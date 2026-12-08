Country Explorer CLI 

Project Description:

    Country Explorer CLI is a Python command-line application that uses the REST Countries API to retrieve country information and allow users to interact with the data.

    The application downloads country records and simplifies the API JSON response into simplier Python dictionaries, and provides an interactive menu to explore all of the countries' data.

    Users are able to search for countries, filter countries by region, display all countries available information in a clean format, and compare two countries.

API Used:

    This project uses the REST Countries API (v5) to retrieve the following data
        - Country name
        - Capital
        - Region
        - Population

    API Website: https://restcountries.com/

    The application uses authenticated requests and pagination to retrieve country data at startup of program.

    NO API Key is stored in the source code.

Features:

    1. Search by Country name:

        Searches for countries using a case-insensitive and partial name matching search. (ex. searching land will return multiple countries containing those letters such as Greenland, Finland, Iceland etc.)

    2. Filter by Region

        Find countries within a specified region, such as Europe, Asia, Africa, or the Americas. Results are sorted ny population from largest to smallest.

    3. Display all countries

        Displays the complete downloaded dataset with each country's name, capital, region and population.

    4. Compare Two Countries

        Enter two country names to compare their capitals, regions and populations. If population data is available for both countries, this feature identifies which country has the larger population and caculates the difference in population.

    5. Quit

        Exits the application.

Requirements:

    - Python 3.13 or newer
    - Internet connection
    - REST Countries API key
    - Python package: requests


Installation:
    1. Clone the repository: 
   
    2. Create a virtual environment: 
        python 3 -m venv . venv
   
    3. Activate the virtual environment(macOS/Linux): 
        source .venv/bin/activate
   
    4. Install the required dependencies: 
        python -m pip install -r requirements.txt

    This application requires an API Key from REST Countries.

    Obtain an API key through https://restcountries.com/

    On macOS or Linux, set the environment variable in your terminal:
        export RESTCOUNTRIES_API_KEY="YOUR_API_KEY_HERE"

    Replace "YOUR_API_KEY_HERE" with your own API key.

    The application retrieves it using: 
        api_key = os.environ.get("RESTCOUNTRIES_API_KEY") 

    REMEMBER don't commit any API Key to GitHub or code any API key to main.py.

Running the Application:
    Once the virtual environment has been activated and the API key has been configured in your terminal run:
        python main.py
    
    Once done the menu will appear and will continue to appear until the user enters "5."
