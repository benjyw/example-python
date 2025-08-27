
import importlib.resources

def test_library_build_files() -> None:
    def iterate(traversable: importlib.resources.abc.Traversable):
        for item in traversable.iterdir():
            if item.is_dir():
                iterate(item)
            elif item.name == "BUILD":
                print(f"Validating {item}")
                with item.open("r") as fp:
                    content = fp.read()
                    print(f"  Content: {content}")
                    print("-------------------------")

    iterate(importlib.resources.files("helloworld"))
