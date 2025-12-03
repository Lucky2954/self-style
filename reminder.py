import time
import threading
from plyer import notification,tts

# ====== 配置区 ======
REMIND_INTERVAL_MIN = 1  # 每隔多少分钟提醒一次（例如 30 分钟）
MESSAGE = "起来活动一下！"  # 提醒内容
USE_TTS = False  # 是否启用语音朗读（True/False）


# ===================

def send_notification():
    """发送桌面通知 + 语音（可选）"""
    notification.notify(
        title="定时提醒",
        message=MESSAGE,
        timeout=5  # 通知显示 5 秒
    )
    if USE_TTS:
        try:
            tts.speak(MESSAGE)
        except Exception as e:
            print(f"[警告] 语音提醒失败: {e}")


def reminder_loop():
    """循环定时提醒"""
    while True:
        time.sleep(REMIND_INTERVAL_MIN * 60)
        send_notification()


if __name__ == "__main__":
    print(f"✅ 定时提醒已启动，每 {REMIND_INTERVAL_MIN} 分钟提醒一次...")
    print("按 Ctrl+C 退出程序")

    # 立即提醒一次（可选）
    send_notification()

    try:
        reminder_loop()
    except KeyboardInterrupt:
        print("\n👋 程序已退出")