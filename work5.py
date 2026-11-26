






orders = []

while True:
    main_menu = input("1.formel   2.informel   3.exit and show:")
    while True:
        match main_menu:
            case "1":
                formel_menu = input("1.suit  2.dress  3.exit:")
                match formel_menu:
                    case "1":
                        size = input("your size:")
                        color = input("color:")
                        price = int(input("price:"))
                        num = int(input("number:"))
                        price_final = price * num * 1.1
                        orders.append([size, color,price,price_final])
                        if orders:
                            for i in range(len(orders)):
                                print("size:", orders[i][0])
                                print("color:", orders[i][1])
                                print("price:", orders[i][2])
                                print("pardakhti:", orders[i][3])
                                print("------------------------")
                        else:
                            print("no orders yet.")
                            break
                    case "2":
                        size = input("your size:")
                        color = input("color:")
                        price = int(input("price:"))
                        num = int(input("number:"))
                        price_final = price * num * 1.1
                        orders.append([size, color,price,price_final])
                        if orders:
                            for i in range(len(orders)):
                               
                                print("size:", orders[i][0])
                                print("color:", orders[i][1])
                                print("price:", orders[i][2])
                                print("pardakhti:", orders[i][3])
                                print("------------------------")
                        else:
                            print("no orders yet.")
                            break
                    case "3":
                        break
            case "2":
                informel_menu = input("1.Tshirts   2.jackets   3.winter  4.kids   5.shoes   6.exit:")
                match informel_menu:
                    case "1":
                        shirts_menu = input("1.short_sleeve tshirt   2.long_sleeve tshirt   3.exit:")
                        match shirts_menu:
                            case "1":
                                size = input("your size:")
                                color = input("color:")
                                price = int(input("price:"))
                                num = int(input("number:"))
                                price_final = price * num * 1.1
                                orders.append([size, color,price,price_final])
                                if orders:
                                    for i in range(len(orders)):

                                        print("size:", orders[i][0])
                                        print("color:", orders[i][1])
                                        print("price:", orders[i][2])
                                        print("pardakhti:", orders[i][3])
                                        print("------------------------")
                                else:
                                    print("no orders yet.")
                                    break
                            case "2":
                                size = input("your size:")
                                color = input("color:")
                                price = int(input("price:"))
                                num = int(input("number:"))
                                price_final = price * num * 1.1
                                orders.append([size, color,price,price_final])
                                if orders:
                                    for i in range(len(orders)):
                                        print("size:", orders[i][0])
                                        print("color:", orders[i][1])
                                        print("price:", orders[i][2])
                                        print("pardakhti:", orders[i][3])
                                        print("------------------------")
                                else:
                                    print("no orders yet.")
                                    break
                            case "3":
                                break
                    case "2":
                        jackets_menu = input("1.biker jacket   2.blazer   3.bomber jacket   4.exit:")
                        match jackets_menu:
                            case "1":
                                size = input("your size:")
                                color = input("color:")
                                price = int(input("price:"))
                                num = int(input("number:"))
                                price_final = price * num * 1.1
                                orders.append([size, color,price,price_final])
                                if orders:
                                    for i in range(len(orders)):
                                        print("size:", orders[i][0])
                                        print("color:", orders[i][1])
                                        print("price:", orders[i][2])
                                        print("pardakhti:", orders[i][3])
                                        print("------------------------")
                                else:
                                    print("no orders yet.")
                                    break
                            case "2":
                                size = input("your size:")
                                color = input("color:")
                                price = int(input("price:"))
                                num = int(input("number:"))
                                price_final = price * num * 1.1
                                orders.append([size, color,price,price_final])
                                if orders:
                                    for i in range(len(orders)):
                                        print("size:", orders[i][0])
                                        print("color:", orders[i][1])
                                        print("price:", orders[i][2])
                                        print("pardakhti:", orders[i][3])
                                        print("------------------------")
                                else:
                                    print("no orders yet.")
                                    break
                            case "3":
                                size = input("your size:")
                                color = input("color:")
                                price = int(input("price:"))
                                num = int(input("number:"))
                                price_final = price * num * 1.1
                                orders.append([size, color,price,price_final])
                                if orders:
                                    for i in range(len(orders)):
                                        print("size:", orders[i][0])
                                        print("color:", orders[i][1])
                                        print("price:", orders[i][2])
                                        print("pardakhti:", orders[i][3])
                                        print("------------------------")
                                else:
                                    print("no orders yet.")
                                    break
                            case "4":
                                break
                    case "3":
                        winter_menu = input("1.hoodies   2.sweaters   3.coats   4.exit:")
                        match winter_menu:
                            case "1":
                                size = input("your size:")
                                color = input("color:")
                                price = int(input("price:"))
                                num = int(input("number:"))
                                price_final = price * num * 1.1
                                orders.append([size, color,price,price_final])
                                if orders:
                                    for i in range(len(orders)):
                                        print("size:", orders[i][0])
                                        print("color:", orders[i][1])
                                        print("price:", orders[i][2])
                                        print("pardakhti:", orders[i][3])
                                        print("------------------------")
                                else:
                                    print("no orders yet.")
                                    break
                            case "2":
                                size = input("your size:")
                                color = input("color:")
                                price = int(input("price:"))
                                num = int(input("number:"))
                                price_final = price * num * 1.1
                                orders.append([size, color,price,price_final])
                                if orders:
                                    for i in range(len(orders)):
                                        print("size:", orders[i][0])
                                        print("color:", orders[i][1])
                                        print("price:", orders[i][2])
                                        print("pardakhti:", orders[i][3])
                                        print("------------------------")
                                else:
                                    print("no orders yet.")
                                    break
                            case "3":
                                coat_menu = input("1.trench coat   2.puffer    3.faux fur coat   4.exit:")
                                match coat_menu:
                                    case "1":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "2":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "3":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "4":
                                        break
                            case "4":
                                break
                    case "4":
                        kids_menu = input("1.baby clothes   2.girl's clothing   3.boy's clothing")
                        match kids_menu:
                            case "1":
                                baby_menu = input("1.bodysuit  2.romper  3.sleepsuit   4.baby bib   5.baby set  6.swaddle  7.exit")
                                match baby_menu:
                                    case "1":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "2":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "3":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "4":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "5":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "6":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "7":
                                        break
                            case "2":
                                girl_menu = input("1.dress  2.skirt  3.top  4.jeans  5.sweater  6.blouse  7.shorts  8.exit")
                                match girl_menu:
                                    case "1":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "2":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "3":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "4":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "5":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "6":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "7":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "8":
                                        break
                            case "3":
                                boy_menu = input("1.shirts  2.jeans  3.T-shirts  4.joggers  5.shorts  6.sweatshirt  7.suit  8.jacket  9.exit")
                                match boy_menu:
                                    case "1":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "2":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "3":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "4":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "5":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "6":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "7":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "8":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "9":
                                        break
                    case "5":
                        shoes_menu = input("1.casual shoes    2.heels    3.boots   4.sandals   5.exit:")
                        match shoes_menu:
                            case "1":
                                casual_menu = input("1.sneakers   2.loafers   3.canvas   4.slip_on   5.exit:")
                                match casual_menu:
                                    case "1":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "2":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "3":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "4":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "5":
                                        break
                            case "2":
                                heels_menu = input("1.mary janes   2.wedge heels   3.stilettos  4.platform heels   5.exit:")
                                match heels_menu:
                                    case "1":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "2":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "3":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "4":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "5":
                                        break
                            case "3":
                                boots_menu = input("1.chelsea   2.ankle   3.knee-high    4.over-the-knee  5.cowboy   6.heeled   7.exit:")
                                match boots_menu:
                                    case "1":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "2":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "3":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "4":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "5":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "6":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "7":
                                        break
                            case "4":
                                sandals_menu = input("1.heeled  2.flat  3.slides   4.flip-flops   5.exit:")
                                match sandals_menu:
                                    case "1":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "2":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "3":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "4":
                                        size = input("your size:")
                                        color = input("color:")
                                        price = int(input("price:"))
                                        num = int(input("number:"))
                                        price_final = price * num * 1.1
                                        orders.append([size, color,price,price_final])
                                        if orders:
                                            for i in range(len(orders)):
                                                print("size:", orders[i][0])
                                                print("color:", orders[i][1])
                                                print("price:", orders[i][2])
                                                print("pardakhti:", orders[i][3])
                                                print("------------------------")
                                        else:
                                            print("no orders yet.")
                                            break
                                    case "5":
                                        break
                            case "5":
                                break
                    case "6":
                        break
            case "3":
                if orders:
                    total_price = 0
                    for i in range(len(orders)):
                        total_price =+ orders[i][3]
                        print(orders)
                        print("pardakhtie shoma:", total_price)
                        print("thanks for choosing us.")
                    break
                else:
                    print("no orders yet.")
                    break
