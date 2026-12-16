import display
import portfolio
import analyzer

class PortfolioMain:
    def __init__(self, analyzer, display):
        self.analyzer = analyzer
        self.display = display

    # main function
    def main(self):
        while True:
            self.display.option()
            choice = int(input("Choose an Option: "))
            if 0 <= choice <= 17:
                #USING MATCH/CASE
                match choice:
                    case 0:
                        break
                    case 1:
                        self.display.display_portfolio()
                    case 2:
                        self.display.display_portfolio_balances()
                    case 3:
                        self.display.display_number_of_assets()
                    case 4:
                        self.display.display_largest_position()
                    case 5:
                        self.display.display_smallest_position()
                    case 6:
                        self.display.display_highest_qty()
                    case 7:
                        self.display.display_portfolio_status()
                    case 8:
                        self.display.watchlist("AAPL", "NVDA", "BTC", "TSLA")
                    case 9:
                        print(self.analyzer.search_asset())
                    case 10:
                        print(self.analyzer.add_asset())
                    case 11:
                        print(self.analyzer.remove_asset())
            else:
                print("Invalid Option. Please choose a valid option (0-11).")

if __name__ == "__main__":

    the_analyzer = analyzer.PortfolioAnalyzer()

    the_display = display.PortfolioDisplay(the_analyzer)

    app = PortfolioMain(
        the_analyzer,
        the_display
    )

    app.main()