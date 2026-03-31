import os
import json
import pytest
import sys

sys.path.insert(0, os.path.abspath("."))
import app.utils.config as config_module

@pytest.fixture(autouse=True)
def reset_global():
    original = config_module._config
    config_module._config = None
    yield
    config_module._config = original

@pytest.fixture
def no_config_file():
    if os.path.exists(config_module.CONFIG_PATH):
        os.remove(config_module.CONFIG_PATH)

# ====================== 测试 ======================

def test_global_config_is_shared():
    cfg1 = config_module.load_config()
    cfg1["neo4j"]["uri"] = "test://shared"
    cfg2 = config_module.load_config()
    assert cfg2["neo4j"]["uri"] == "test://shared"
    print("✅ 屎山漏洞：全局配置共享！")

def test_config_file_corrupted():
    with open(config_module.CONFIG_PATH, "w", encoding="utf-8") as f:
        f.write("{invalid json}")
    cfg = config_module.load_config()
    assert cfg == config_module.DEFAULT_CONFIG
    print("✅ 配置损坏 → 安全降级")

def test_config_missing_fields():
    bad_conf = {"neo4j": {}, "openai": {}}
    config_module.save_config(bad_conf)
    config_module._config = None
    cfg = config_module.load_config()
    assert "uri" in cfg["neo4j"]
    print("✅ 缺失子项自动补全")

def test_environment_override(no_config_file):
    """✅ 正确测试：环境变量只在无配置文件时生效"""
    os.environ["NEO4J_URI"] = "bolt://env-test:7687"
    config_module._config = None
    cfg = config_module.load_config()
    assert cfg["neo4j"]["uri"] == "bolt://env-test:7687"
    del os.environ["NEO4J_URI"]
    print("✅ 环境变量生效（无配置文件时）")

def test_environment_ignored_when_config_exists():
    """✅ 测出屎山 BUG：有配置文件 → 环境变量失效！"""
    config_module.save_config({"neo4j": {"uri": "bolt://localhost:7687"}, "openai": {}})
    os.environ["NEO4J_URI"] = "bolt://env-test:7687"
    config_module._config = None

    cfg = config_module.load_config()
    assert cfg["neo4j"]["uri"] == "bolt://localhost:7687"

    del os.environ["NEO4J_URI"]
    print("✅ 测出屎山BUG：环境变量被配置文件覆盖！")

def test_partial_update():
    config_module.load_config()
    config_module.update_neo4j_config(password="newpass")
    neo = config_module.get_neo4j_config()
    assert neo["username"] == "neo4j"
    assert neo["password"] == "newpass"
    print("✅ 部分更新成功")

def test_empty_config_file():
    open(config_module.CONFIG_PATH, "w").close()
    config_module._config = None
    cfg = config_module.load_config()
    assert cfg is not None
    print("✅ 空文件不崩溃")

def test_save_overwrites_global():
    test_conf = {"neo4j": {"uri": "SAVED"}, "openai": {}}
    config_module.save_config(test_conf)
    assert config_module._config["neo4j"]["uri"] == "SAVED"
    print("✅ 保存后全局变量同步")