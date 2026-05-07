class Arxitektor:
    def __init__(self, ism, familiya, yosh):
        self.ism = ism
        self.familiya = familiya
        self.yosh = yosh

    def info(self):
        print(f"Ismi: {self.ism}")
        print(f"Familiyasi: {self.familiya}")
        print(f"Yoshi: {self.yosh}")

    def ismni_ozgartir(self, yangi_ism):
        self.ism = yangi_ism

    def yoshni_ozgartir(self, yangi_yosh):
        self.yosh = yangi_yosh

arxitektor = Arxitektor("Ali", "Valiyev", 30)
arxitektor.info()
arxitektor.ismni_ozgartir("Hasan")
arxitektor.yoshni_ozgartir(31)
arxitektor.info()
