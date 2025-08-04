from kivy.app import App
from kivy.uix.button import Button

class TestApp(App):
    def build(self):
        btn = Button(text='Clique em mim!')
        btn.bind(on_press=self.on_button_press)
        return btn

    def on_button_press(self, instance):
        instance.text = 'Você clicou!'

if __name__ == '__main__':
    TestApp().run()
