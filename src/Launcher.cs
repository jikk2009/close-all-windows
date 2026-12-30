using System;
using System.Runtime.InteropServices;

internal static class Program
{
    [DllImport("user32.dll", CharSet = CharSet.Unicode)]
    private static extern int MessageBoxW(IntPtr hWnd, string text, string caption, uint type);

    private const string TaskName = "OneClickCloseAll";

    [STAThread]
    private static void Main()
    {
        try
        {
            Type serviceType = Type.GetTypeFromProgID("Schedule.Service");
            if (serviceType == null)
            {
                MessageBoxW(IntPtr.Zero,
                    "没能启动「关窗」。\n\n无法连接 Windows 任务计划程序。",
                    "关窗", 0x00000030);
                return;
            }

            dynamic service = Activator.CreateInstance(serviceType);
            service.Connect();
            dynamic folder = service.GetFolder("\\");
            dynamic task = folder.GetTask(TaskName);
            task.Run(null);
        }
        catch (COMException ex)
        {
            if ((uint)ex.ErrorCode == 0x80070002)
            {
                MessageBoxW(IntPtr.Zero,
                    "没能启动「关窗」。\n\n后台任务 OneClickCloseAll 不存在。\n请重新运行安装包里的「安装.cmd」。",
                    "关窗", 0x00000030);
            }
            else
            {
                MessageBoxW(IntPtr.Zero,
                    "没能启动「关窗」。\n\n" + ex.Message + "\n\n请重新运行安装包里的「安装.cmd」。",
                    "关窗", 0x00000030);
            }
        }
        catch (Exception ex)
        {
            MessageBoxW(IntPtr.Zero, "启动失败：" + ex.Message + "\n\n请重新运行安装包里的「安装.cmd」。", "关窗", 0x00000010);
        }
    }
}
