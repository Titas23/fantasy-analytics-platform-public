from config.loader import ConfigLoader

def main():

    config = ConfigLoader('config/base.yaml').load()

    print(config)
if __name__ == '__main__':
    main()