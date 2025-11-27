from rich import print
import time
def main_550W():
    user=''
    userpassword=''
    print("[b][u][cyan]已启动：[/cyan][/u][/b] [u][green]L os-550w[/green][/u]")
    while(True):
        cz=input("550W<<")
        if cz=='exit':
            break
        if cz=='system':
            while(True):
                cz=input("550W\system<<")
                if cz=='exit':
                    break
                if cz=='Override':
                    print("550W正在覆写中...")
                    time.sleep(1)
                    print("[b][u][red]正在构建底层文件[/red][/u][/b]")

def main():
    user=''
    userpassword=''
    print("[b][u][cyan]已启动：[/cyan][/u][/b] [u][green]L os[/green][/u]")
    while(True):
        cz=input(">")
        if cz=='':
            print("[b][u][red]Error 原因：未输入[/red][/u][/b]")
            continue
        if cz=='exit':
            break
        if cz=='550W':
            user=input("请输入用户名")
            if user=='adimn':
                userpassword=input("请输入密码")
                if userpassword=='123456':
                    main_550W()
        else:
            print("[b][u][red]Error 原因：未找到命令[/red][/u][/b]")   
    print("[u][green]已退出[/green][/u]")
    input("按回车退出")
if __name__=='__main__':
    main()