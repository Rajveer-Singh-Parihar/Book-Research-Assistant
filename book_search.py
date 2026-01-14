import requests
from colorama import Fore, Back, Style, init

# Initialize colorama for cross-platform colored terminal output
init(autoreset=True)

def print_banner():
    """Display a beautiful banner for the Book Research Assistant"""
    banner = f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║        {Fore.YELLOW}📚 BOOK RESEARCH ASSISTANT 📚{Fore.CYAN}                       ║
║                                                              ║
║        {Fore.GREEN}Powered by Open Library API{Fore.CYAN}                         ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
    """
    print(banner)

def search_books(query, limit=5):
    """
    Search for books using the Open Library API
    
    Args:
        query (str): Search query for books
        limit (int): Maximum number of results to return
        
    Returns:
        list: List of book dictionaries with relevant information
    """
    base_url = "https://openlibrary.org/search.json"
    params = {
        'q': query,
        'limit': limit
    }
    
    print(f"\n{Fore.YELLOW}🔍 Searching for: {Fore.WHITE}{query}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}⏳ Please wait...{Style.RESET_ALL}\n")
    
    try:
        response = requests.get(base_url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        books = []
        for doc in data.get('docs', []):
            book = {
                'key': doc.get('key'),
                'title': doc.get('title'),
                'author_name': doc.get('author_name'),
                'first_publisher_year': doc.get('first_publish_year'),
                'cover_id': doc.get('cover_i'),
                'language': doc.get('language'),
                'subject': doc.get('subject')
            }
            books.append(book)
            
        return books
        
    except requests.exceptions.Timeout:
        print(f"{Fore.RED}❌ Error: Request timed out. Please try again.{Style.RESET_ALL}")
        return []
    except requests.exceptions.ConnectionError:
        print(f"{Fore.RED}❌ Error: No internet connection. Please check your network.{Style.RESET_ALL}")
        return []
    except requests.exceptions.RequestException as e:
        print(f"{Fore.RED}❌ Error fetching data: {e}{Style.RESET_ALL}")
        return []

def format_list(items, max_items=5):
    """Format a list for display, limiting the number of items shown"""
    if not items:
        return f"{Fore.LIGHTBLACK_EX}N/A{Style.RESET_ALL}"
    
    if isinstance(items, list):
        display_items = items[:max_items]
        result = ", ".join(str(item) for item in display_items)
        if len(items) > max_items:
            result += f" {Fore.LIGHTBLACK_EX}(+{len(items) - max_items} more){Style.RESET_ALL}"
        return result
    return str(items)

def display_book(book, index):
    """Display a single book with beautiful formatting"""
    print(f"{Fore.MAGENTA}{'─' * 70}{Style.RESET_ALL}")
    print(f"{Back.BLUE}{Fore.WHITE} 📖 BOOK #{index} {Style.RESET_ALL}")
    print(f"{Fore.MAGENTA}{'─' * 70}{Style.RESET_ALL}")
    
    # Title
    title = book.get('title') or 'Unknown Title'
    print(f"{Fore.CYAN}📌 Title:{Style.RESET_ALL} {Fore.WHITE}{Style.BRIGHT}{title}{Style.RESET_ALL}")
    
    # Authors
    authors = format_list(book.get('author_name'))
    print(f"{Fore.CYAN}✍️  Author(s):{Style.RESET_ALL} {Fore.GREEN}{authors}{Style.RESET_ALL}")
    
    # Publication Year
    year = book.get('first_publisher_year')
    year_display = f"{Fore.YELLOW}{year}{Style.RESET_ALL}" if year else f"{Fore.LIGHTBLACK_EX}N/A{Style.RESET_ALL}"
    print(f"{Fore.CYAN}📅 First Published:{Style.RESET_ALL} {year_display}")
    
    # Cover ID
    cover_id = book.get('cover_id')
    if cover_id:
        cover_url = f"https://covers.openlibrary.org/b/id/{cover_id}-L.jpg"
        print(f"{Fore.CYAN}🖼️  Cover ID:{Style.RESET_ALL} {Fore.YELLOW}{cover_id}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}🔗 Cover URL:{Style.RESET_ALL} {Fore.BLUE}{cover_url}{Style.RESET_ALL}")
    else:
        print(f"{Fore.CYAN}🖼️  Cover ID:{Style.RESET_ALL} {Fore.LIGHTBLACK_EX}N/A{Style.RESET_ALL}")
    
    # Languages
    languages = format_list(book.get('language'))
    print(f"{Fore.CYAN}🌍 Language(s):{Style.RESET_ALL} {languages}")
    
    # Subjects
    subjects = format_list(book.get('subject'), max_items=3)
    print(f"{Fore.CYAN}🏷️  Subject(s):{Style.RESET_ALL} {subjects}")
    
    # Key (API identifier)
    key = book.get('key') or 'N/A'
    print(f"{Fore.CYAN}🔑 Key:{Style.RESET_ALL} {Fore.LIGHTBLACK_EX}{key}{Style.RESET_ALL}")
    
    print()

def main():
    """Main function to run the Book Research Assistant"""
    print_banner()
    
    # Variable limit set to 5 as requested
    limit = 5
    
    # Interactive user input
    print(f"{Fore.GREEN}Enter your search query (or press Enter for default: 'The Lord of the Rings'):{Style.RESET_ALL}")
    user_query = input(f"{Fore.YELLOW}➤ {Style.RESET_ALL}").strip()
    
    # Use default if no input provided
    if not user_query:
        user_query = "The Lord of the Rings"
        print(f"{Fore.LIGHTBLACK_EX}Using default query: {user_query}{Style.RESET_ALL}")
    
    # Search for books
    results = search_books(user_query, limit)
    
    # Display results
    if results:
        print(f"\n{Back.GREEN}{Fore.BLACK} ✅ Found {len(results)} book(s) {Style.RESET_ALL}\n")
        
        for i, book in enumerate(results, 1):
            display_book(book, i)
        
        print(f"{Fore.MAGENTA}{'═' * 70}{Style.RESET_ALL}")
        print(f"{Fore.GREEN}✨ Search completed successfully! ✨{Style.RESET_ALL}\n")
    else:
        print(f"\n{Back.RED}{Fore.WHITE} ❌ No books found or an error occurred {Style.RESET_ALL}\n")

if __name__ == "__main__":
    main()
