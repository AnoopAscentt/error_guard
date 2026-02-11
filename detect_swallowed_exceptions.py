import ast
import sys
from pathlib import Path


class SwallowedExceptionVisitor(ast.NodeVisitor):
    def __init__(self, filename):
        self.filename = filename
        self.errors = []

    def visit_ExceptHandler(self, node):
        # Detect generic exceptions:
        # except:
        # except Exception:
        # except BaseException:
        is_generic = (
            node.type is None or
            (
                isinstance(node.type, ast.Name)
                and node.type.id in ("Exception", "BaseException")
            )
        )

        if is_generic:
            # Check if block contains 'raise'
            has_raise = any(
                isinstance(n, ast.Raise)
                for n in ast.walk(node)
            )

            # Check if block calls a notify function
            has_notify = any(
                isinstance(n, ast.Call)
                and getattr(n.func, "attr", "").lower() == "notify"
                for n in ast.walk(node)
            )

            if not has_raise and not has_notify:
                self.errors.append(
                    f"{self.filename}:{node.lineno} "
                    f"Generic exception swallowed (must raise or notify)"
                )

        self.generic_visit(node)


def scan_file(path):
    try:
        tree = ast.parse(path.read_text())
    except SyntaxError:
        return []

    visitor = SwallowedExceptionVisitor(path)
    visitor.visit(tree)
    return visitor.errors


def main():
    errors = []

    # Scan src folder only
    for file in Path("src").rglob("*.py"):
        errors.extend(scan_file(file))

    if errors:
        print("\n❌ Swallowed exceptions detected:\n")
        print("\n".join(errors))
        sys.exit(1)

    print("✅ No swallowed exceptions found")


if __name__ == "__main__":
    main()
