#!/usr/bin/python3

import os
import tkinter as tk
import tkinter.messagebox as msg
from getpass import getuser

# 定义“用户的错误”和“顺利结束”
class UserError(Exception):
    pass
class Done(BaseException):
    pass

# 操作系统选择
select_system=tk.Tk()
select_system.geometry("400x200")
select_system.title("请选择你的操作系统")
firstbox_result1=tk.StringVar()
firstbox_items=tk.Listbox(select_system,listvariable=firstbox_result1)
for i in ["Windows 10/11","macOS","Ubuntu/Debian (Linux)"]:
    firstbox_items.insert("end",i)
firstbox_items.pack()

def runnnnn():# 主函数
    firstbox_result=firstbox_items.get(firstbox_items.curselection())
    if firstbox_result=="":
        msg.showwarning("GitHub优化器","你还没选择系统！！！")
        raise UserError("You MUST select your system!!!!!!!!!!!!!!!!!!!")

    isWindows=firstbox_result=="Windows10/11"
    ismacOS=firstbox_result=="macOS"
    run_on_windows = "powershell -Command \"Start-Process \"runas\" -ArgumentList \"/user:Administrator `\"cmd /c %s`\"\" -NoNewWindow\"\""

    # 提权
    if isWindows:
        os.system(run_on_windows%"takeown /f \"C:/Windows/System32/drivers/etc/hosts\" /r /d y")
        os.system(run_on_windows%"icacls \"C:/Windows/System32/drivers/etc/hosts\" /grant %username%:(F) /t")
    else:
        os.system("sudo chown %s /etc/hosts"%getuser())

    # 修改hosts

    word="\n"+("""
    140.82.113.3 github.com
    199.232.69.194 github.global.ssl.fastly.net
    """.strip())

    with open("C:/Windows/System32/drivers/etc/hosts" if isWindows else "/etc/hosts","a+") as f:
        if word in f.readlines():
            msg.showwarning("GitHub优化器","已经优化过了！")
            raise Done
        f.write(word)

    # 刷新DNS缓存

    if isWindows:
        os.system("ipconfig /flushdns")
    elif ismacOS:
        os.system("sudo dscacheutil -flushcache")
    else:
        os.system("sudo systemd-resolve --flush-caches")

    # 提醒完成操作
    msg.showinfo("GitHub优化器","优化完毕！")

    raise Done
  # return 0; # C++程序员的《习惯》

#启动按钮

go=tk.Button(select_system,text="出发！",command=runnnnn)
go.pack()

#主循环

select_system.mainloop()

#本项目使用GPL3协议！！！