from seleniumbase import SB
from extractor import extract_labeled_dates
import json

NOG_NUMBER = "3054780"

with SB(uc=True) as sb:

    # Open Website
    sb.open("https://www.guatecompras.gt/")

    sb.sleep(7)

    # Enter NOG
    sb.type(
        "#ctl00_ContentBlockHolder_txtInputNOG",
        NOG_NUMBER
    )

    sb.sleep(8)

    # Click Search
    sb.click(
        "#ctl00_ContentBlockHolder_imgBtnNOG"
    )

    # Manual Cloudflare verification
    input(
        "\nSolve Cloudflare manually "
        "then press ENTER..."
    )

    # Wait for final page load
    sb.wait_for_ready_state_complete(timeout=45)

    print("\nSearch completed.")
    print("Current URL:", sb.get_current_url())

    # Get page HTML
    html = sb.get_page_source()

    # Extract dates
    data = extract_labeled_dates(html)

    # Add NOG
    data["nog"] = NOG_NUMBER

    # Save JSON
    with open("output.json", "w") as f:
        json.dump(data, f, indent=4)

    print("\nFinal Extracted Data:\n")
    print(json.dumps(data, indent=4))

    # Save screenshot
    sb.save_screenshot("final_page.png")

    input("\nPress ENTER to close...")