🎨 Whiteboard

A simple and interactive digital whiteboard application built with Python, Tkinter, and Pillow.

Whiteboard allows users to draw freely, create shapes, add text, change colors, erase drawings, undo actions, and clear the canvas through an easy-to-use graphical interface.

✨ Features
🖊️ Freehand drawing with a customizable brush size
🧹 Eraser tool
▭ Rectangle tool
⭕ Oval/circle tool
📏 Straight line tool
🔤 Text tool
🎨 Color picker
🌈 Built-in color palette
↩️ Undo the last drawing action
🗑️ Clear the entire canvas
🖌️ Adjustable brush size from 1 to 20
🖼️ Custom tool icons
🖥️ Fixed-size desktop interface
🛠️ Technologies Used
Python 3
Tkinter — GUI framework
Pillow (PIL) — image support
ttk — themed Tkinter widgets
OS — file/path handling
📂 Project Structure
Whiteboard/
│
├── main.py
│
├── Image/
│   ├── brush.png
│   ├── eraser.png
│   ├── rectangular.png
│   ├── oval.png
│   ├── line.png
│   ├── text.png
│   ├── eyedropper.png
│   ├── undo.png
│   └── clear.png
│
└── README.md


Make sure the Image folder and all required icon files are located in the same project directory as main.py.

🚀 Installation
1. Clone the Repository
git clone <YOUR-REPOSITORY-URL>

1. Navigate to the Project Directory
cd Whiteboard

1. Install Pillow

Tkinter is normally included with Python, but Pillow is required for image-related functionality.

pip install Pillow

▶️ Run the Application

Run the following command:

python main.py


The Whiteboard window will open.

🖥️ How to Use
🖊️ Pen

Select the brush icon and drag the mouse across the canvas to draw.

The brush size can be adjusted using the slider at the bottom-left of the application.

🧹 Eraser

Click the eraser icon and draw over existing content.

The eraser works by drawing with the canvas background color (white).

▭ Rectangle

Select the rectangle tool and drag from one point to another to create a rectangle.

⭕ Oval

Select the oval tool and drag across the canvas to create an oval or circle.

📏 Line

Select the line tool and drag between two points to create a straight line.

🔤 Text

Select the text tool and click anywhere on the canvas.

A dialog box will appear where you can enter your text.

🎨 Color Picker

Click the color-picker icon to open the system color chooser.

Select a color and it will become the active drawing color.

🌈 Color Palette

The built-in palette provides several predefined colors:

Black
Red
Green
Blue
Orange
Purple
Brown
Yellow
Pink
Gray

Click any color to make it the active drawing color.

↩️ Undo

Click the undo button to remove the most recently created drawing element.

The application keeps track of created canvas objects so they can be removed one at a time.

🗑️ Clear

Click the clear button to remove everything from the whiteboard.

Warning: The clear operation removes all canvas objects at once.

🎚️ Brush Size

The brush slider supports sizes between:

1 → 20


The selected brush size is used for:

Freehand drawing
Rectangles
Ovals
Lines
🎨 Default Colors

The application starts with:

black


The active color can be changed using either the built-in palette or the color picker.

📦 Requirements

Python:

Python 3.x


Python package:

Pillow


Install Pillow with:

pip install Pillow

🧩 Main Components
Whiteboard

The Whiteboard class manages the application's graphical interface and drawing functionality.

Canvas



Drawing System

Mouse events are used to create drawings:

Button-1       → Start drawing
B1-Motion      → Draw while moving
ButtonRelease  → Finish shapes

Undo System

Every created canvas item is stored in:

self.drawn_items


When the undo button is clicked, the last item is deleted.

⚠️ Important Notes
Run the program from the project directory.
Keep the Image folder in the correct location.
File names are case-sensitive on some operating systems.
The application expects the following image paths:
Image/brush.png
Image/eraser.png
Image/rectangular.png
Image/oval.png
Image/line.png
Image/text.png
Image/eyedropper.png
Image/undo.png
Image/clear.png


If any of these files are missing, the application may fail during startup.

🔮 Future Improvements

Possible improvements for future versions:

💾 Save drawings as PNG/JPG
📂 Open previously saved whiteboards
↪️ Redo functionality
🖍️ Highlighter tool
🧽 Better eraser that removes objects instead of painting white
🔲 Filled shapes
🔠 Adjustable text size and font
📋 Copy/paste canvas objects
🔄 Rotate and resize objects
⌨️ Keyboard shortcuts
🌙 Dark mode
🖼️ Background image support
📤 Export drawings as PDF
🖱️ Mouse-wheel zoom
📱 Touch/stylus support
🤝 Contributing

Contributions are welcome!

Fork the repository.
Create a new branch.
git checkout -b feature/new-feature

Make your changes.
Commit your changes.
git commit -m "Add new feature"

Push your branch.
git push origin feature/new-feature

Open a Pull Request.
📄 License

This project currently does not specify a license.

If you plan to distribute the project publicly, consider adding an appropriate open-source license such as MIT.

👨‍💻 Author

ZeroDayAsh

⭐ Support

If you find Whiteboard useful, consider giving the repository a ⭐ on GitHub!

📌 Project Summary

Whiteboard is a lightweight desktop drawing application developed using Python and Tkinter. It provides essential whiteboard functionality including freehand drawing, shapes, text, colors, erasing, undo, and canvas clearing in a simple graphical interface.

Quick Start
pip install Pillow
python main.py


🎨 Draw. Create. Experiment.
