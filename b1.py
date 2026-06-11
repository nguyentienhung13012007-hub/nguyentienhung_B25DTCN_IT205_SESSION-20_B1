import logging
import os


logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class InvalidAmountError(Exception):
    """Raised when amount <= 0."""


class InsufficientBalanceError(Exception):
    """Raised when balance is not enough."""


class Wallet:
    """MoMo Wallet."""

    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        """
        Deposit money into wallet.
        """
        if amount <= 0:
            raise InvalidAmountError

        self.balance += amount

        logging.info(
            f"Deposit successful: +{amount} VND. "
            f"Current Balance: {self.balance}"
        )

    def transfer(self, phone, amount):
        """
        Transfer money.
        """
        if amount <= 0:
            raise InvalidAmountError

        if amount > self.balance:
            raise InsufficientBalanceError

        if amount >= 10000000:
            logging.warning(
                f"High value transaction detected: "
                f"{amount} VND to {phone}"
            )

        self.balance -= amount

        logging.info(
            f"Transfer successful: -{amount} VND to "
            f"{phone}. Current Balance: {self.balance}"
        )

    def show_balance(self):
        """
        Return current balance.
        """
        logging.info(
            f"Balance checked. Current Balance: {self.balance}"
        )

        return self.balance


def deposit_money(wallet):
    """Handle deposit feature."""

    print("\n--- NẠP TIỀN VÀO VÍ ---")

    while True:
        try:
            amount = int(input("Nhập số tiền cần nạp: "))

            wallet.deposit(amount)

            print(
                f"\nNạp tiền thành công: +{amount:,} VND"
            )
            print(
                f"Số dư hiện tại: {wallet.balance:,} VND"
            )

            break

        except ValueError:
            print("Lỗi: Vui lòng nhập số tiền hợp lệ.")

            logging.error(
                "ValueError: Invalid numeric input for deposit."
            )

        except InvalidAmountError:
            print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")

            logging.error(
                f"InvalidAmountError: "
                f"Attempted to process {amount} VND."
            )


def transfer_money(wallet):
    """Handle transfer feature."""

    print("\n--- CHUYỂN TIỀN ---")

    while True:
        phone = input(
            "Nhập số điện thoại người nhận: "
        )

        if phone.isdigit() and len(phone) == 10:
            break

        print("Số điện thoại phải gồm đúng 10 chữ số.")

    try:
        amount = int(
            input("Nhập số tiền cần chuyển: ")
        )

        wallet.transfer(phone, amount)

        print(
            f"\nChuyển tiền thành công tới "
            f"số điện thoại {phone}"
        )
        print(
            f"Số tiền đã chuyển: {amount:,} VND"
        )
        print(
            f"Số dư còn lại: {wallet.balance:,} VND"
        )

    except ValueError:
        print("Lỗi: Vui lòng nhập số tiền hợp lệ.")

        logging.error(
            "ValueError: Invalid numeric input for transfer."
        )

    except InvalidAmountError:
        print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")

        logging.error(
            f"InvalidAmountError: "
            f"Attempted to process {amount} VND."
        )

    except InsufficientBalanceError:
        print(
            "Giao dịch thất bại: "
            "Số dư của bạn không đủ."
        )

        logging.error(
            f"InsufficientBalanceError: "
            f"Attempted to transfer {amount} VND "
            f"with balance {wallet.balance} VND."
        )


def read_logs():
    """Display last 5 log records."""

    print(
        "\n--- 5 SỰ KIỆN GẦN NHẤT "
        "TRONG HỆ THỐNG ---"
    )

    if not os.path.exists(
        "momo_transactions.log"
    ):
        print(
            "Chưa có lịch sử giao dịch nào "
            "trong hệ thống."
        )
        return

    with open(
        "momo_transactions.log",
        "r",
        encoding="utf-8"
    ) as file:
        logs = file.readlines()

    if not logs:
        print(
            "Chưa có lịch sử giao dịch nào "
            "trong hệ thống."
        )
        return

    for index, log in enumerate(logs[-5:], start=1):
        print(f"{index}. {log.strip()}")


def display_balance(wallet):
    """Display current balance."""

    print("\n--- SỐ DƯ VÍ MOMO ---")

    balance = wallet.show_balance()

    print(
        f"Số dư hiện tại: {balance:,} VND"
    )


def display_menu():
    """Display menu."""

    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem lịch sử hệ thống")
    print("4. Xem số dư tài khoản")
    print("5. Thoát chương trình")
    print("====================================")


def main():
    """Main program."""

    wallet = Wallet()

    while True:
        display_menu()

        choice = input(
            "Chọn chức năng (1-5): "
        )

        match choice:
            case "1":
                deposit_money(wallet)

            case "2":
                transfer_money(wallet)

            case "3":
                read_logs()

            case "4":
                display_balance(wallet)

            case "5":
                print(
                    "Cảm ơn bạn đã sử dụng dịch vụ."
                )

                logging.info(
                    "System shutdown"
                )

                break

            case _:
                print(
                    "Lựa chọn không hợp lệ."
                )


if __name__ == "__main__":
    main()