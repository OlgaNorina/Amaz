# Main

import sys


def main() -> int:
    if len(sys.argv) != 2:
        pass
    
    try:
        config = load_config(sys.argv[1])
        
