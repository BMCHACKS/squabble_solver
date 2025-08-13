import colorama
from colorama import Fore, Style

def out_colored_msg(msg: str, color: str):
    try:
        match color.lower():
            case 'r' : return Fore.RED + msg + Style.RESET_ALL
            case 'b' : return Fore.LIGHTBLUE_EX + msg + Style.RESET_ALL
            case 'g' : return Fore.LIGHTGREEN_EX + msg + Style.RESET_ALL
            case 'y' : return Fore.LIGHTYELLOW_EX + msg + Style.RESET_ALL
            case 'v' : return Fore.LIGHTMAGENTA_EX + msg + Style.RESET_ALL
            case _ :
                print(
                    '[NOTE] Only possible values for colors are r, b, g, y, v'
                )
    except:
        print(Fore.RED + "[ERROR] -> def out_colored_msg() " + Style.RESET_ALL)


